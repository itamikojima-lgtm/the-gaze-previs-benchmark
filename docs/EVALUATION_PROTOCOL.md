# Evaluation protocol v0.1

## 1. Historical pilot versus prospective benchmark
DMGC-P01 is observational. Its eight archived annotations may be recalculated, but thresholds (center 5%, area absolute 10%) are descriptive targets, not proof of a formally passed benchmark. All prospective experiments must pre-register the comparison arms, annotation policy, missingness, and acceptance criteria before generation.

## 2. Alignment and annotation
Use native decoded frames, preserve original clips and hashes, record fps, frame counts, audio, resolution, model, job ID if safe, seed if exposed, exact prompt, reference hashes/roles and generation settings. Align by timestamp using reference 24 fps frame index 0–359; do not time-warp to improve scores. Record surplus/missing frames separately. Use consistent 320 x 180 coordinates for historical comparability (or normalized coordinates at full resolution). Annotate whole visible-person boxes consistently, x0/y0 inclusive coordinate origin at top-left; area convention (x1-x0)(y1-y0). Document occlusion/cropping/absence and annotation ambiguity; do not silently drop inconvenient frames. Use all 360 frames when feasible and report visibility-conditioned metrics with a coverage denominator and missingness table. Two independent annotators or a validated tracker with manual audit are recommended.

## 3. Metrics
Let C and G be Clay and generated bounding boxes; their centers are midpoints and areas are widths times heights. For W=320,H=180:
- Center displacement (%) = 100 * EuclideanDistance(centerG,centerC) / sqrt(W²+H²).
- Signed area difference (%) = 100 * (areaG/areaC - 1). Also report absolute area difference, mean, linear-interpolated P95, max and coverage. Invalid/zero-area reference boxes are missing, never zero error.
- Prospective: silhouette IoU on equivalent masks (report appearance confounds); stable background landmark reprojection error normalized by diagonal; event timing offsets (seconds and frames); roll angle error only with validated orientation estimation; per-phase metrics and temporal consistency. 3D pose/camera error requires independent calibrated reconstruction; do not infer it from bbox displacement.
- Visual ratings: use a declared rubric with two reviewers and disagreement reporting for motion, identity, style, spatial coherence, pose, timing and optics; separate perceived effects from physical optical validation. Historical 87/100 was subjective and provisional; do not pool with new rubric without re-scoring.

## 4. Future controlled comparisons
Freeze geometry, camera, duration, prompt, reference art, provider/model and available seeds; vary only proxy shading (Clay vs flat unlit vs silhouette vs style-mapped). Use at least 3–4 takes per arm where feasible; include image-only control separately. Record every take and report per-take results, mean/spread, failure rate and uncertainty; paired seeds only where supported. Do not present a selected best take as the population result. Texture mapping may alter visual conditioning; disclose this additional factor.

## 5. Reporting and release gates
Arithmetic check must pass; report sample count, exact metric, selection and limitations next to results. The historical 1.1984% is not trajectory accuracy. The historical +37.9416% area change may reflect framing and/or silhouette differences. Technical validation and independent review are separate from creative approval. Missing optical/geometry evidence is not a pass. No causal conclusion from this pilot.

## RC2 evidence boundary
The eight annotations are included, but both source videos and comparison images are withheld. Arithmetic is reproducible; label accuracy, alignment and media provenance cannot be independently verified from this package. Historical results remain descriptive.

## RC2 evidence boundary
The eight annotations are included, but both source videos and comparison images are withheld. Arithmetic is reproducible; label accuracy, alignment and media provenance cannot be independently verified from this package. Historical results remain descriptive.
