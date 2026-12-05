#!/usr/bin/env python3
"""Optimise a client's raw photos for the web (resize, strip metadata, WebP/JPEG/AVIF, srcset manifest).

Client photos arrive as 3-15 MB camera/phone files (JPEG, PNG, HEIC). This script makes web-sized
copies before anything enters the repo:
  * never upscales; keeps aspect ratio
  * applies EXIF orientation, then strips EXIF/GPS metadata (privacy)
  * slugified file names: "Deluxe Room 01.JPG" -> deluxe-room-01-1600.webp
  * writes manifest.json with width/height/bytes and a ready `srcset` string per image
  * warns about files over --max-kb

Backends (auto-detected in this order): Pillow (pip install pillow), ffmpeg, cwebp (webp only),
macOS sips (jpg only). HEIC input is converted with sips first when the backend can't read it.

Usage:
  python3 optimize_images.py raw/ src/assets/photos/ --max-width 2400 --format jpg      # feed astro:assets
  python3 optimize_images.py raw/ public/img/ --widths 640,1024,1600,2400 --format webp  # ready-made srcset
  python3 optimize_images.py raw/hero.jpg public/img/ --widths 1600 --quality 72 --max-kb 250
  python3 optimize_images.py raw/ out/ --dry-run
"""
import argparse
import json
import os
import re
import shutil
import struct
import subprocess
import sys
import tempfile

EXTS = {".jpg", ".jpeg", ".png", ".webp", ".heic", ".heif", ".tif", ".tiff", ".avif"}


def slug(name):
    s = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    return s or "image"


def exif_orientation(path):
    """Read EXIF Orientation (tag 0x0112) from a JPEG with the stdlib. Returns 1..8 (1 = normal)."""
    try:
        with open(path, "rb") as f:
            if f.read(2) != b"\xff\xd8":
                return 1
            while True:
                marker = f.read(2)
                if len(marker) < 2 or marker[0] != 0xFF:
                    return 1
                size = struct.unpack(">H", f.read(2))[0]
                if marker[1] == 0xE1:
                    data = f.read(size - 2)
                    if not data.startswith(b"Exif\x00\x00"):
                        continue
                    t = data[6:]
                    end = "<" if t[:2] == b"II" else ">"
                    ifd = struct.unpack(end + "I", t[4:8])[0]
                    n = struct.unpack(end + "H", t[ifd:ifd + 2])[0]
                    for i in range(n):
                        e = t[ifd + 2 + i * 12: ifd + 14 + i * 12]
                        tag, typ = struct.unpack(end + "HH", e[:4])
                        if tag == 0x0112:
                            return struct.unpack(end + "H", e[8:10])[0]
                    return 1
                if marker[1] in (0xDA, 0xD9):
                    return 1
                f.seek(size - 2, 1)
    except Exception:
        return 1


def have_pillow():
    try:
        import PIL  # noqa: F401
        return True
    except Exception:
        return False


def pick_backend(want, fmt):
    order = ["pillow", "ffmpeg", "cwebp", "sips"] if want == "auto" else [want]
    for b in order:
        if b == "pillow" and have_pillow():
            return b
        if b == "ffmpeg" and shutil.which("ffmpeg") and shutil.which("ffprobe"):
            return b
        if b == "cwebp" and shutil.which("cwebp") and fmt == "webp":
            return b
        if b == "sips" and shutil.which("sips") and fmt == "jpg":
            return b
    return None


def probe_size(path, backend):
    if backend == "pillow":
        from PIL import Image, ImageOps
        with Image.open(path) as im:
            im = ImageOps.exif_transpose(im)
            return im.size
    if shutil.which("ffprobe"):
        r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                            "stream=width,height", "-of", "csv=p=0:s=x", path], capture_output=True, text=True)
        m = re.search(r"(\d+)x(\d+)", r.stdout)
        if m:
            w, h = int(m.group(1)), int(m.group(2))
            if exif_orientation(path) in (5, 6, 7, 8):
                w, h = h, w
            return w, h
    if shutil.which("sips"):
        r = subprocess.run(["sips", "-g", "pixelWidth", "-g", "pixelHeight", path], capture_output=True, text=True)
        w = re.search(r"pixelWidth: (\d+)", r.stdout)
        h = re.search(r"pixelHeight: (\d+)", r.stdout)
        if w and h:
            return int(w.group(1)), int(h.group(1))
    raise RuntimeError("cannot read image size (install Pillow or ffmpeg)")


FF_ORIENT = {2: "hflip", 3: "hflip,vflip", 4: "vflip", 5: "transpose=0", 6: "transpose=1", 7: "transpose=3", 8: "transpose=2"}


def encode(src, dst, width, fmt, q, backend):
    if backend == "pillow":
        from PIL import Image, ImageOps
        with Image.open(src) as im:
            im = ImageOps.exif_transpose(im)
            if im.width > width:
                im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS if hasattr(Image, "LANCZOS") else Image.Resampling.LANCZOS)
            if fmt == "jpg":
                im = im.convert("RGB")
                im.save(dst, "JPEG", quality=q, optimize=True, progressive=True)
            elif fmt == "webp":
                im.save(dst, "WEBP", quality=q, method=6)
            else:
                im.save(dst, "AVIF", quality=q)
        return
    if backend == "ffmpeg":
        vf = []
        o = exif_orientation(src)
        if o in FF_ORIENT:
            vf.append(FF_ORIENT[o])
        vf.append(f"scale='min({width},iw)':-2:flags=lanczos")
        codec = {"webp": ["-c:v", "libwebp", "-quality", str(q), "-compression_level", "6"],
                 "jpg": ["-q:v", str(max(2, min(31, round((100 - q) / 5) + 1)))],
                 "avif": ["-c:v", "libaom-av1", "-still-picture", "1", "-crf", str(max(10, 63 - q // 2))]}[fmt]
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-noautorotate", "-i", src, "-vf", ",".join(vf),
               "-map_metadata", "-1", "-frames:v", "1", *codec, dst]
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode:
            raise RuntimeError(r.stderr.strip()[-300:])
        return
    if backend == "cwebp":
        r = subprocess.run(["cwebp", "-quiet", "-q", str(q), "-metadata", "none", "-resize", str(width), "0", src, "-o", dst],
                           capture_output=True, text=True)
        if r.returncode:
            raise RuntimeError(r.stderr.strip())
        return
    if backend == "sips":
        r = subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", str(q), "--resampleWidth", str(width),
                            src, "--out", dst], capture_output=True, text=True)
        if r.returncode:
            raise RuntimeError(r.stderr.strip())
        return
    raise RuntimeError(f"unknown backend {backend}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input", help="image file or folder (not recursive unless --recursive)")
    ap.add_argument("output", help="output folder (created if missing)")
    ap.add_argument("--widths", help="comma list of widths for a srcset, e.g. 640,1024,1600,2400")
    ap.add_argument("--max-width", type=int, default=2400, help="single output capped to this width (default 2400)")
    ap.add_argument("--format", choices=["webp", "jpg", "avif"], default="webp")
    ap.add_argument("--quality", type=int, default=78)
    ap.add_argument("--max-kb", type=int, default=250, help="warn when an output is larger (hero budget 250, others 150)")
    ap.add_argument("--backend", choices=["auto", "pillow", "ffmpeg", "cwebp", "sips"], default="auto")
    ap.add_argument("--recursive", action="store_true")
    ap.add_argument("--dry-run", action="store_true", help="list what would be written")
    a = ap.parse_args()

    backend = pick_backend(a.backend, a.format)
    if not backend:
        sys.exit(f"no backend for --format {a.format}: install Pillow (pip install pillow) or ffmpeg")
    widths = sorted({int(w) for w in a.widths.split(",")}) if a.widths else [a.max_width]

    files = []
    if os.path.isdir(a.input):
        for root, dirs, names in os.walk(a.input):
            for n in sorted(names):
                if os.path.splitext(n)[1].lower() in EXTS and not n.startswith("."):
                    files.append(os.path.join(root, n))
            if not a.recursive:
                break
    elif os.path.isfile(a.input):
        files = [a.input]
    if not files:
        sys.exit(f"no images found in {a.input}")
    os.makedirs(a.output, exist_ok=True)
    tmp = tempfile.mkdtemp(prefix="optimg-")
    manifest, warned, seen = {}, 0, set()
    print(f"backend={backend} format={a.format} widths={widths} files={len(files)}")
    for src in files:
        stem = slug(os.path.splitext(os.path.basename(src))[0])
        base = stem
        i = 2
        while base in seen:
            base = f"{stem}-{i}"
            i += 1
        seen.add(base)
        work = src
        if os.path.splitext(src)[1].lower() in (".heic", ".heif") and backend != "pillow":
            if not shutil.which("sips"):
                print(f"SKIP {src}: HEIC needs Pillow+pillow-heif or macOS sips")
                continue
            work = os.path.join(tmp, base + ".jpg")
            subprocess.run(["sips", "-s", "format", "jpeg", src, "--out", work], capture_output=True)
        try:
            w0, h0 = probe_size(work, backend)
        except Exception as e:
            print(f"SKIP {src}: {e}")
            continue
        outs = []
        for w in widths:
            tw = min(w, w0)  # never upscale
            if any(o["width"] == tw for o in outs):
                continue  # don't write duplicates when several widths exceed the original
            name = f"{base}-{tw}.{a.format}" if a.widths else f"{base}.{a.format}"
            dst = os.path.join(a.output, name)
            th = round(h0 * tw / w0)
            if a.dry_run:
                print(f"would write {dst} ({tw}x{th})")
                outs.append({"path": name, "width": tw, "height": th, "bytes": None})
                continue
            try:
                encode(work, dst, tw, a.format, a.quality, backend)
            except Exception as e:
                print(f"FAIL {src} -> {name}: {e}")
                continue
            kb = os.path.getsize(dst) / 1024
            try:
                tw, th = probe_size(dst, backend)  # real output size (encoders round to even)
            except Exception:
                pass
            flag = ""
            if kb > a.max_kb:
                flag = f"  WARN > {a.max_kb} KB (lower --quality or width)"
                warned += 1
            outs.append({"path": name, "width": tw, "height": th, "bytes": os.path.getsize(dst)})
            print(f"{os.path.basename(src)} -> {name} {tw}x{th} {kb:.0f} KB{flag}")
        if outs:
            manifest[base] = {"source": os.path.basename(src), "original": [w0, h0], "outputs": outs,
                              "srcset": ", ".join(f"{o['path']} {o['width']}w" for o in outs),
                              "aspect": round(w0 / h0, 4)}
    if not a.dry_run:
        mpath = os.path.join(a.output, "manifest.json")
        old = {}
        if os.path.exists(mpath):
            try:
                old = json.load(open(mpath))
            except Exception:
                old = {}
        old.update(manifest)
        with open(mpath, "w") as f:
            json.dump(old, f, indent=2)
        print(f"manifest: {mpath} ({len(manifest)} images, {warned} over budget)")
    shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
