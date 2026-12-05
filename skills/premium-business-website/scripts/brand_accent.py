#!/usr/bin/env python3
"""Turn a client's brand colour into Apple-style accent tokens (one accent, contrast-safe).

Apple's DESIGN.md uses one interactive colour (Action Blue #0066cc), a focus variant (#0071e3)
and a brighter variant for dark tiles (#2997ff). This script derives the same three roles from
the client's logo colour:
  --color-primary          darkened until white text on it reaches 4.5:1 (buttons, links on light)
  --color-primary-focus    a slightly lighter sibling, >= 3:1 on white (focus rings)
  --color-primary-on-dark  lightened until it reaches 4.5:1 on the dark tile #272729
Purple/violet hues are refused (house rule of this skill) with safe fallbacks suggested.

Usage:
  python3 brand_accent.py '#c8a24a'
  python3 brand_accent.py c8a24a --css          # just the CSS custom properties
  python3 brand_accent.py '#0f6e6e' --json
Exit codes: 0 ok, 2 bad input, 3 refused (purple/violet).
"""
import argparse
import colorsys
import json
import re
import sys

WHITE, INK, TILE = "#ffffff", "#1d1d1f", "#272729"
FALLBACKS = {"deep teal": "#0f6e6e", "forest": "#2f5d3a", "terracotta": "#b4532a", "warm brass": "#8a6a1f", "apple blue": "#0066cc"}
PURPLE_HUE = (255, 330)  # degrees: indigo-violet-purple-magenta


def parse(h):
    h = h.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if not re.fullmatch(r"[0-9a-fA-F]{6}", h):
        raise ValueError(f"not a hex colour: {h!r}")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def hexc(rgb):
    return "#" + "".join(f"{round(max(0, min(1, c)) * 255):02x}" for c in rgb)


def lum(rgb):
    def ch(c):
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    la, lb = lum(a), lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def shift(rgb, target_ok, step):
    """Move HLS lightness by `step` until target_ok(rgb) is true (or bounds hit)."""
    h, l, s = colorsys.rgb_to_hls(*rgb)
    for _ in range(200):
        c = colorsys.hls_to_rgb(h, l, s)
        if target_ok(c):
            return c
        l = min(1, max(0, l + step))
    return colorsys.hls_to_rgb(h, l, s)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("colour", help="brand colour from the logo, e.g. '#c8a24a'")
    ap.add_argument("--css", action="store_true", help="print only the CSS custom properties")
    ap.add_argument("--json", action="store_true", help="print JSON")
    a = ap.parse_args()
    try:
        base = parse(a.colour)
    except ValueError as e:
        print(e, file=sys.stderr)
        sys.exit(2)
    white, tile = parse(WHITE), parse(TILE)
    h, l, s = colorsys.rgb_to_hls(*base)
    hue = round(h * 360)
    if PURPLE_HUE[0] <= hue <= PURPLE_HUE[1] and s > 0.15 and 0.08 < l < 0.95:
        msg = {"refused": True, "input": hexc(base), "hue": hue,
               "reason": "purple/violet hue is not allowed as the accent",
               "fallbacks": FALLBACKS}
        print(json.dumps(msg, indent=2) if a.json else
              f"REFUSED {hexc(base)} (hue {hue}°): purple/violet accents are not allowed.\n"
              "Pick a neutral-friendly fallback and tell the client why:\n" +
              "\n".join(f"  {k:12} {v}" for k, v in FALLBACKS.items()))
        sys.exit(3)
    if s < 0.08:
        note = "Logo colour is near-neutral; consider an ink-only UI or a fallback accent."
    else:
        note = ""
    primary = shift(base, lambda c: contrast(c, white) >= 4.5, -0.01)
    focus = shift(primary, lambda c: True, 0)  # start equal
    ph, pl, ps = colorsys.rgb_to_hls(*primary)
    for dl in (0.06, 0.04, 0.02, 0.0):
        cand = colorsys.hls_to_rgb(ph, min(1, pl + dl), ps)
        if contrast(cand, white) >= 3.0:
            focus = cand
            break
    on_dark = shift(base, lambda c: contrast(c, tile) >= 4.5, +0.01)
    out = {
        "input": hexc(base), "hue": hue,
        "input_contrast_on_white": round(contrast(base, white), 2),
        "input_contrast_on_dark_tile": round(contrast(base, tile), 2),
        "primary": hexc(primary), "primary_white_text_contrast": round(contrast(primary, white), 2),
        "primary_focus": hexc(focus), "primary_focus_on_white": round(contrast(focus, white), 2),
        "primary_on_dark": hexc(on_dark), "primary_on_dark_contrast": round(contrast(on_dark, tile), 2),
        "note": note,
    }
    css = (f"  --color-primary: {out['primary']};\n"
           f"  --color-primary-focus: {out['primary_focus']};\n"
           f"  --color-primary-on-dark: {out['primary_on_dark']};")
    if a.json:
        print(json.dumps(out, indent=2))
    elif a.css:
        print(css)
    else:
        print(f"input            {out['input']}  hue {hue}°  on white {out['input_contrast_on_white']}:1  on dark tile {out['input_contrast_on_dark_tile']}:1")
        print(f"primary          {out['primary']}  white text {out['primary_white_text_contrast']}:1 (need >= 4.5)")
        print(f"primary-focus    {out['primary_focus']}  on white {out['primary_focus_on_white']}:1 (need >= 3)")
        print(f"primary-on-dark  {out['primary_on_dark']}  on #272729 {out['primary_on_dark_contrast']}:1 (need >= 4.5)")
        if note:
            print("note: " + note)
        print("\nPaste into the @theme block of src/styles/global.css:\n" + css)


if __name__ == "__main__":
    main()
