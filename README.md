# Shravanam Lab — Spiritual Listening Library

Independent trilingual learning companion for adult devotees aged 50+.

## Source collections

| Source domain | Collection | Content |
|---|---|---|
| kathasindhu.com | KathaSindhu | BG 1.1 audio collection; two original recordings |
| prabhupadavani.org | Śrīla Prabhupāda Nectar | Original Prabhupāda Vani lectures and transcriptions |

**Permanent routing rule:** every Prabhupada Vani source belongs to Śrīla Prabhupāda Nectar, never KathaSindhu. The website derives the collection from the source hostname, independent of lesson category. Keep the original publisher and link visible; only tag scripture chapter/verse when verified. Use the historic discourse date when known, distinguishing it from a publication date.

## Learning design

- English, Odia and Hindi, one shared record per recording; separate static OG/Twitter URLs and cards.
- Six questions with suggested answers, four blanks, five one-word questions, five matching pairs, three directed tasks, three activities, six applications, and five fictional Indian cases.
- The KathaSindhu lessons use transcript-derived approximate listening ranges; deep seeking was not verified. Prabhupada Vani's 19 February 1966 introduction uses topic references because timestamps and duration were not verified.
- ColoursLab 108 palettes, dark/light, large text, local-only reflection and progress.
- Original audio and transcripts remain with their publishers. No audio or full transcript reproduced; learning content is independently paraphrased/adapted. No affiliation or endorsement implied.
- Social sharing is user-initiated. Platform caches may delay previews. Normal branch deployment uses default rose cards; Instagram posts need separate image upload.

## GitHub Pages

Current deployment: main / root. Use `python build.py` for default rose social cards. For colour-matched sharing across all palettes, install Python Pillow with RAQM, DejaVu Sans, Noto Sans Oriya and Noto Sans Devanagari and run `python build.py --all --output _site`; publish _site using GitHub Actions. This builds three languages × 108 variants per recording plus the library. The theme manifest activates exact palette-specific share URLs only when all variants are deployed. Do not change Pages settings without the repository owner's approval.

To add a recording: verify source transcript, unique stable ID, source domain, scripture references, dates, speaker, and duration where available; create a single trilingual record in lessons.json; preserve existing canonical URLs. No invented dates or timestamps.
