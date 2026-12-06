# THE GAZE — Previs Benchmark v0.1.1

Release package: **v0.1.1**. Benchmark dataset and historical experiment: **v0.1**, unchanged. See [changelog](CHANGELOG.md).

**Exploratory research release • single-shot case study**

By **Sound In Form**.

A single-shot exploratory case study of numerical camera design and screen-space comparison, not a validated model leaderboard or proof of video model superiority. The model was reported to consume a rendered reference, not this JSON directly.

## Contents
- `camera/`: V2.9.3 master, historical metrics, V2.9.4 static overlay and validation code.
- `previs/keyframes/`: ten selected pairs of proxy sample inputs, renderer, and archived numeric output table.
- `evaluation/`: eight manual bounding-box samples and arithmetic verifier.
- `docs/`: protocol, limitations, provenance, validation and file-specific licenses.

A Clay reference video, environment atlas and reported prompt are included under `references/` for viewing only; see their separate rights notice. No generated video, comparison image or character reference image is included. The renderer produces images locally; these are derived proxies, not the historical full video. The generated video and character reference artwork are withheld. The geometry, joints and rendering code may embody creative design; see LICENSE.md for the existing file-specific grants and third-party rights boundaries.

See [reference materials](references/README.md) for the reported inputs, seed and separate usage terms.

## Reproduction
Windows / Python 3.12.10 was tested in a fresh virtual environment with pinned packages in `requirements.txt`. Clone the release tag with `git clone --branch v0.1.1 https://github.com/itamikojima-lgtm/the-gaze-previs-benchmark.git` (manifest coverage verification requires a Git checkout). From the repository directory:

```sh
python scripts/verify_checksums.py
python -m pip install -r requirements.txt
python evaluation/verify_metrics.py
python camera/build_overlay.py --source camera/camera_master_v293.json --output camera/derived_scene_v294.json
python camera/validate_overlay.py camera/camera_master_v293.json
python previs/keyframes/render.py --output-dir build/keyframes
python scripts/check_reproduction.py build/keyframes
python scripts/verify_checksums.py
```

The renderer writes 20 PNGs, three contact sheets and a new CSV under `build/keyframes/` by default. The archived CSV remains unchanged. The reproduction checker compares the generated numeric rows with the archive; it does not establish pixel identity. Sheet fonts use DejaVu if available, otherwise Pillow's default; optional `GAZE_FONT_REGULAR` and `GAZE_FONT_BOLD` select font paths. Fonts may affect sheets; byte/pixel reproducibility across environments is not established. Output images and caches are ignored by `.gitignore`.

## Findings and boundaries
Eight purposively selected frames out of 360 (2.22%) yield mean 2D bounding-box center displacement 1.1984% of the frame diagonal and mean signed area difference +37.9416%. These are not 3D camera trajectory errors; selection, annotation and appearance differences limit interpretation. Neither complete 15-second rendering nor Seedance generation has been reproduced. Historical focus error 33,152,751,616 px remains unresolved; see limitations.

In pre-release validation, all 1,801 camera samples were preserved by the overlay builder, proxy validation and arithmetic passed, renderer exited successfully, and its 10 numeric rows matched the supplied CSV. Historical 20/20 archived image equality was reported previously; archived individual images were not supplied here, so it was not independently rechecked in RC2. See `docs/VALIDATION_REPORT.json`.

`SHA256SUMS` hashes all tracked release files except itself. Run `python scripts/verify_checksums.py` from a checkout before and after reproduction. Maintainers regenerate it with `python scripts/verify_checksums.py --write` after staging release changes. GitHub Actions runs these checks automatically. See [LICENSE.md](LICENSE.md) for file-specific MIT and CC BY 4.0 licensing and attribution.
