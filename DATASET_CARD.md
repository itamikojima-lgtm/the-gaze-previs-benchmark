# Dataset card — THE GAZE v0.1

One 15-second virtual shot and one reported generated take; no human-participant study. Exploratory, not representative. Attribution: Sound In Form.

## Composition
Camera JSON contains 1,801 position/velocity and orientation/focal samples, endpoints 0–15 s at 120 Hz. Coordinates: seconds, meters, m/s, quaternion xyzw, mm; local +X right, +Y up, -Z forward; scene +Z up. The overlay contains 14 blocks, a ring and four ribbons. Historical frame metrics contain 360 rows. Ten selected keyframe inputs and a static proxy renderer are included, but the historical full-video renderer and original frame-selection manifest are not.

Eight hand-estimated visible-person bounding boxes at 320 × 180 are purposively selected; they are neither a random sample nor full coverage. The generated video and comparison images needed to independently check annotations are excluded; a Clay reference is included for viewing. Metadata and provider records are historical and incomplete. The owner-reported prompt and environment atlas are included under separate rights terms; character reference is described by role only.

## Uses and restrictions
Inspect camera representation and proxy checks, recalculate arithmetic and design follow-up experiments. Do not infer full 3D camera accuracy, statistical generality, or a causal advantage. Geometry and joint coordinates can reveal design and pose; open data terms cannot reliably reserve expressive content already included in a licensed file. The specified data and documents are licensed under CC BY 4.0; see `LICENSE.md` for exact scope and attribution.

## Verification and provenance
The source ZIP's 28 recorded checksums matched. Pre-release validation and its environment are documented in `docs/VALIDATION_REPORT.json`; `SHA256SUMS` identifies current files. Provenance contains historical claims and identifiers, not independent proof of authorship or rights.
