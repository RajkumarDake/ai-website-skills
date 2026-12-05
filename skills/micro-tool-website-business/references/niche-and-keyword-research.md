# Niche and keyword research (Step 1: find and validate the problem)

The videos call this the hardest step: "the rest is easy."

## A. Sources of problems
1. **Your own problems.** These have the highest success rate. When you hit a problem you Google it, and that search is the signal. Example: he had no ruler, searched "online scale", and found ugly ruler sites, which led to realonlineruler.com. He says the tools he built for his own problems are the ones that lasted longest for him.
2. **Your field.** As a YouTuber he wanted the fonts in other creators' thumbnails, which led to a font finder. A lawyer, doctor, CA, business owner or developer will each meet different problems, so ideas stay unique.
3. **Friends and family:** ask what annoys them.
4. **Reddit / Quora mining:** Google this, with the quotes:
   ```
   "is there a tool for" site:reddit.com
   "is there a tool for" site:quora.com
   ```
   Read the posts and keep clicking Next. For a long thread, paste its URL into Gemini, Claude or ChatGPT and ask it to extract tool ideas.
5. **Ask an LLM** for *problems*, not for website ideas. Blog wording: "What are small everyday problems people face that could be solved with a simple web tool?"
6. **Capture everything.** Note every problem in your phone's notes app when it happens, and research it later in free time.

Keep only problems that are **small** (fewer searchers means less competition and no big companies), solvable **without a paid API** (low cost keeps the site alive for the 6–12 months ranking can take), and ideally **static**.

## B. Validation checks (all should pass before building)
1. **Find the market's keyword.** Your phrasing ≠ the market's. He searched "online scale", but every ranking site says "online ruler", so the main keyword is the word the ranking sites use in their titles and domains.
2. **Volume.** Use the Ahrefs free Keyword Generator (ahrefs.com/keyword-generator). Look at volume and ignore its KD number; you judge difficulty yourself (check 4).
   - About **100** a month = easy, about **1,000** = medium, about **10,000** = tough.
   - Beginners should start at 100–1,000. He "generally sticks to 1,000–10,000".
   - Volume is shown for **one country (US)**. Other countries and languages add more volume and usually have less competition.
3. **Competitor UX audit.** Open every result on pages 1–2. Use the site on desktop and on a phone (DevTools device toolbar). Write down every flaw:
   - missing dark mode, or dark mode that breaks
   - wrong UI placement (scale on the wrong edge)
   - links opening new tabs
   - outdated data (no iPhone 17 / M5 in device lists)
   - requires `https://` to be typed
   - layout shifts on mobile
   - paid-only results with no "free only" filter
   - too bloated (a SaaS, not a micro-tool)
   - shows "Unknown device" and silently falls back to a default (96 ppi), so measurements are wrong; beat it with better auto-detection/calibration (video 1)
   Also note their good ideas worth matching (e.g. credit-card manual calibration). Your site must cover all their flaws.
4. **DIY difficulty (SERP intent).** Read pages 1–4 for the keyword.
   - Good signs: top results don't have the exact keyword in their domain (e.g. a multi-tool site where your tool is one page, or an old high-authority site), or they are .net/.in.
   - Golden keyword: off-intent results on pages 1–3 such as Play Store links, PDFs, blogs, odd sites, **Reddit or Quora threads**, or a government page by page 4. That means Google has nothing good to show. Reddit on page 1–2 is best; page 3 is OK but harder.
   - A site on a free subdomain (video 2 saw a `*.vercel.app` link on page 3) ranking for the keyword is another sign the competition is weak.
5. **Competitor traffic.** Use the Ahrefs Website Traffic Checker. Paste the closest competitor's URL and read monthly organic traffic, top keywords, countries and the trend. Example: a font detector grew from 3.8k (Mar 2025) to ~51k a month, so the keyword has potential. If a page-2 site still gets traffic, you can rank too.
6. **Expand features from the keyword list.** Related terms reveal variants. "Font finder" led to: by image, by URL/website, from PDF, from GIF, and a logo font finder. Plan **one page per variant**, so you rank for each.
7. **Supporting keywords.**
   - Ahrefs "Related"/"Matching terms".
   - Google autocomplete: type the keyword then a SPACE (suffixes), a SPACE before the keyword (prefixes), or a letter before it.
   - Run `python3 scripts/google_suggest.py "<keyword>"` to do all three automatically.
8. **FAQ questions.**
   - Ahrefs "Questions" tab: dedupe near-identical questions and keep the highest-volume one.
   - Google "People Also Ask": scroll, use the next page, or search `what <keyword>` if it doesn't appear. Expanding a question loads more.
   - `google_suggest.py` also prints what/how/can/is questions.

Record the results in `templates/idea-validation-scorecard.md`. Build only if checks 1–5 pass.

## C. Worked examples from the videos
| Idea | Main keyword | Volume (US) | Verdict |
|---|---|---|---|
| Online ruler | online ruler (not "online scale") | ~1,000 | Passed: weak competitor UX, top domains lack the exact keyword, gov site on page 4 → built realonlineruler.com |
| Font finder | font finder (~10k, hard); font detector by image ~1k; font extractor ~100 | mixed | Competitive. Reddit only on page 3. Built anyway as a demo (fontfinderai.com), with variant pages |

## D. Country and language play
- US-English content earns the most per visitor (highest CPM), but everyone targets the US.
- The same keyword in another language or country (e.g. Brazil/Portuguese: "régua tamanho real") can be far easier to rank. A fully localised single-language site or i18n routes (`/pt/`) with hreflang captures it. Prompts are in `templates/prompts.md` §13–14.

## Added: idea filters the videos imply but don't list
- The tool's core job should work client-side in the browser, which keeps it static and free.
- It should be useful within 10 seconds, with no sign-up.
- It should be evergreen (not a fad) and have ad-friendly intent (AdSense policy-safe topics: no adult, gambling, weapons, copyrighted downloads).
