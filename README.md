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

## Completion badges, certificates and LMS evidence

Every lesson (all three languages) celebrates a newly checked section, with reduced-motion fallback. All 10 section checkboxes must be checked before certificate issuance. Learners enter their name and explicitly acknowledge that the QR/share link contains the name and completion details. Downloads: certificate PDF/PNG, badge PNG, and JSON evidence. The QR is generated locally, and points to completion.html with a fragment-encoded record; the URL contains no IP. Shareable records are **self-attested**, not digitally signed, independently verified, or automatically synced to an LMS. A recipient can view the record without access to the originating device and download a shareable certificate. The timestamp is from the learner device clock (UTC and timezone; legacy progress without a timestamp is timestamped on first full-completion visit). For LMS use, upload the file or submit the link as an assignment/evidence; automatic completion needs an authorized LMS integration and a server-backed verification method.

Optional IP detection only runs after a learner clicks Detect public IP. The browser calls ipify's public IP endpoint without names or lesson details, and no IP is included in the public link or badge. Learners can opt into including the detected network public IP and detection time in the private certificate and JSON. IP is not persisted in the learner's browser storage and is not a unique device ID; detection failure must not prevent issuance. Device type is a coarse local browser estimate. Existing progress remains on the device; section timestamp data applies to newly completed sections. The QR library is bundled locally (see QR-LICENSE.txt).
