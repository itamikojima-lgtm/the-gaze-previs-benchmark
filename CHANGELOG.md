# v0.1.1 — Reproducibility and public audit patch

Release package: v0.1.1. Benchmark dataset and historical experiment: v0.1 (unchanged).

## Changes
- Correct contact-sheet heading encoding; generate proxy images and CSV in a separate output directory.
- Add SHA-256 manifest coverage and byte verification before and after reproduction.
- Add automated checks of the eight archived bounding-box annotations, the static proxy and ten keyframe metric rows (20 proxy images and three contact sheets).
- Clarify file-specific license grants and third-party rights boundaries; remove duplicated limitations and record provenance.
- No changes to archived camera samples, measured values, reference media or original license texts.

## Reproduce
Clone the v0.1.1 tag (a Git checkout is needed for manifest coverage checks) and follow README.md. The release workflow requires successful integrity and reproduction checks on the exact main commit before creating the tag and publishing the release.

## Scientific boundaries
One reported take, eight purposively selected annotations, and static proxy validation only. No independent verification of withheld footage, full-video reproduction, pixel identity, provider metadata, third-party rights, or the historical focus anomaly is claimed. See docs/LIMITATIONS.md. Reference media and prompt retain their separate rights notice in references/README.md.
