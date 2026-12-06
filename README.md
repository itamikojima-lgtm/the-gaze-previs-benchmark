# THE GAZE — Previs Benchmark v0.1

**Exploratory research release • single-shot case study**

By **Sound In Form**.

A single-shot exploratory case study of numerical camera design and screen-space comparison, not a validated model leaderboard or proof of video model superiority. The model was reported to consume a rendered reference, not this JSON directly.

## Contents
- `camera/`: V2.9.3 master, historical metrics, V2.9.4 static overlay and validation code.
- `previs/keyframes/`: ten selected pairs of proxy sample inputs, renderer, and archived numeric output table.
- `evaluation/`: eight manual bounding-box samples and arithmetic verifier.
- `docs/`: protocol, limitations, provenance, validation and proposed licenses.

A Clay reference video, environment atlas and reported prompt are included under `references/` for viewing only; see their separate rights notice. No generated video, comparison image or character reference image is included. The renderer produces images locally; these are derived proxies, not the historical full video. The generated video and character reference artwork are withheld. The geometry, joints and rendering code may nevertheless embody creative design; their licensing scope requires rights-holder review.

See [reference materials](references/README.md) for the reported inputs, seed and separate usage terms.

## Reproduction
Windows / Python 3.12.10 was tested in a fresh virtual environment with pinned packages in `requirements.txt`. From this directory:

```sh
python -m pip install -r requirements.txt
python evaluation/verify_metrics.py
python camera/build_overlay.py --source camera/camera_master_v293.json --output camera/derived_scene_v294.json
python camera/validate_overlay.py camera/camera_master_v293.json
python previs/keyframes/render.py
```

The renderer writes 20 PNGs, three contact sheets and overwrites `previs/keyframes/camera_and_metrics.csv`. Run in a disposable copy if preserving the archive. Sheet fonts use DejaVu if available, otherwise Pillow's default; optional `GAZE_FONT_REGULAR` and `GAZE_FONT_BOLD` select font paths. Fonts may affect sheets; byte/pixel reproducibility across environments is not established. Output images and caches are ignored by `.gitignore`.

## Findings and boundaries
Eight purposively selected frames out of 360 (2.22%) yield mean 2D bounding-box center displacement 1.1984% of the frame diagonal and mean signed area difference +37.9416%. These are not 3D camera trajectory errors; selection, annotation and appearance differences limit interpretation. Neither complete 15-second rendering nor Seedance generation has been reproduced. Historical focus error 33,152,751,616 px remains unresolved; see limitations.

In pre-release validation, all 1,801 camera samples were preserved by the overlay builder, proxy validation and arithmetic passed, renderer exited successfully, and its 10 numeric rows matched the supplied CSV. Historical 20/20 archived image equality was reported previously; archived individual images were not supplied here, so it was not independently rechecked in RC2. See `docs/VALIDATION_REPORT.json`.

`SHA256SUMS` hashes all packaged files except itself. See [LICENSE.md](LICENSE.md) for file-specific MIT and CC BY 4.0 licensing and attribution.
