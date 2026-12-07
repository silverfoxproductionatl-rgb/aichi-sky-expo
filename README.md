# Aichi Sky Expo — Website Renewal Proposal

Proposal site for Aichi Sky Expo (愛知県国際展示場), designed by **Silver Fox Production ATL, Inc.**
Japanese: `/` · English: `/en/`

## Design settings (Web Design Consultation codes)
D05 Corporate · B01 Trustworthy · S01 Square corners · C06 Frosted glass · K04 Raised · G03 Compact ·
H01 Full-screen photo · L03 Uniform grid · P01 Full bleed · M04 Brand color menu (#004097) · BG1 White · T03 Serif · A03 Lively,
plus playful aviation touches (plane scroll progress, flying jet in the hero, split-flap counters, departure-board events, boarding-pass CTA, take-off back-to-top).

## Structure
```
index.html, en/index.html   generated pages (do not edit by hand)
build/content.py            all text (JA/EN), cards, events, links
build/build.py              template -> pages        python3 build/build.py
assets/css/style.css        styles
assets/js/app.js            shared card modal (tap/click open, swipe/drag/arrows/keys, swipe-down/Esc/outside close, scroll restore)
assets.txt                  photo/video list (local path + source URL)
scripts/fetch-assets.sh     downloads everything in assets.txt
.github/workflows/fetch-assets.yml   runs the download on GitHub and commits the files
```

## Update
1. Edit `build/content.py` (or CSS/JS).
2. Bump `SITE["version"]` in `content.py` (cache busting for CSS/JS), run `python3 build/build.py`.
3. Commit and push to `main`. GitHub Pages redeploys automatically.

## Publish (GitHub Pages)
Settings → Pages → Deploy from a branch → `main` / root. Photos and videos are fetched by the workflow on the first push.

The proposal pages carry `noindex`. Remove the robots meta in `build/build.py` before an official launch.
