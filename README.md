# Shravanam Lab — KathaSindhu

An independent trilingual learning companion to [KathaSindhu's BG 1.1 audio collection](https://kathasindhu.com/explore/audios/5?chapter=1&subCategoryId=1702). Two original recordings remain hosted on KathaSindhu. No audio or full transcripts are reproduced.

- English, Odia, Hindi: shared lesson record per recording, separate static OG / Twitter share URLs and cards.
- Source: timestamped transcripts reviewed across both recordings. Dates and main speaker identity not independently verified. The catalogue labels both BG 1.1, but talks cross-reference other verses. Time ranges guide the listener; audio links open recordings without verified seeking.
- Six paired Q&A, four blanks, five one-word questions, five matching pairs, three directed exercises, three activities, six applications, and five fictional cases per recording. Original learning adaptations for adult devotees 50+.
- ColoursLab 108 palette data reused from existing Shravanam Lab; rose default, dark/light, large-text toggle, local-only reflection and progress.
- No external messaging or tracking. Social sharing is user-initiated. Platform preview caches may delay updates.

## GitHub Pages

For the included default rose static cards, repository owner: Settings → Pages → Deploy from a branch → main / (root) → Save.
The 108 site colour options work immediately; on a branch build, social previews use the included default rose cards.

For social previews matching **all 108 themes**, install Python Pillow with RAQM plus DejaVu Sans, Noto Sans Oriya and Noto Sans Devanagari fonts, then run `python build.py --all --output _site`. Publish `_site` via GitHub Pages Actions. This generates 648 static lesson HTML files and 648 language/theme-specific PNGs plus the library. The `theme-manifest.json` then activates exact theme-specific sharing links. A Pages workflow can use permissions contents:read, pages:write, id-token:write and the official checkout, configure-pages, upload-pages-artifact and deploy-pages actions. The repository owner must configure Pages accordingly.

To add a new audio: verify original transcript and source metadata, create a single new trilingual record in lessons.json, keep a unique stable ID and scripture/title slug, and regenerate. Never claim transcript-derived summaries from titles alone.

This educational site is not an official KathaSindhu product. Source link and chapter references are provided for attribution.
