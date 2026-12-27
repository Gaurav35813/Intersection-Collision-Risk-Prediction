# Research Project Log

## Project

**Title:** Intersection Collision Risk Prediction Using Computer Vision
**Repository:** `https://github.com/Gaurav35813/Intersection-Collision-Risk-Prediction`
**Branch:** `main`
**Last audited:** 2026-12-09

## Problem statement

Investigate whether road-user localization and temporal tracking in intersection video can support prediction of potential collision conflicts. The repository README states an intended pipeline involving vehicle detection/tracking, trajectory analysis, speed estimation, conflict points, and risk estimation. Collision-risk prediction itself is not yet implemented or validated in the inspected code.

## Objectives and research questions

- Build and evaluate exactly two approaches: YOLO11n + ByteTrack and SAM 2.1 segmentation/tracking.
- Compare them under matched data, object categories, observation windows, risk definitions, prediction horizons, and evaluation protocol.
- Determine whether localization/trajectory differences affect collision-risk prediction. This remains an open question; no comparison results are available.

## Dataset audit

**Observed local source:** `data/intersection_video.mp4`, 20,117,736 bytes. The file begins with an ISO Base Media/MP4 `ftyp isom` signature. Its source/provenance, scene/date, license, annotation availability, and completeness are not documented in repository files. OpenCV decoding and video properties could not be checked in this session because the active Python 3.13.13 environment lacks `cv2`; no project dependencies are installed. Do not infer video duration, frame rate, resolution, or validity from the container signature.

`data/main.py` is a duplicate-style OpenCV viewer referencing `intersection_video.mp4` relative to its working directory. It is not listed in the recent tracked file tree and its purpose/provenance is unclear. Preserve it pending review.

**Preprocessing status: IN PROGRESS.** Scripts exist for frame extraction and video processing, and local frame images exist. There is no dataset manifest, annotation inventory, checksum, or verified metadata record.

## Repository structure observed

- `main.py`: OpenCV video viewer/properties script.
- `data/`: local MP4 and `main.py`; data ignored by Git.
- `src/`: detection, ByteTrack, trajectory extraction, track-gap and tracking-quality analysis, camera-motion analysis, plots, and audits.
- `results/`: local CSVs, images, extracted frames, and annotated videos; ignored by Git.
- `bytetrack_custom.yaml`: tracker thresholds/buffer configuration.
- `yolo11n.pt`: local 5,613,764-byte weights file; ignored by Git; exact provenance/version not logged.
- `requirements.txt`: OpenCV, NumPy, Pandas, Matplotlib, Ultralytics, Streamlit, without pinned versions.
- `notebooks/`: directory exists; no notebook files observed.

## Experimental methodology and status

### Experiment 1 — YOLO11n + ByteTrack

**Status: IN PROGRESS (prototype and local outputs present; not independently reproducible/validated).** `src/detect_road_users.py` runs pretrained `yolo11n.pt` inference; it does not train the model. `src/track_road_users.py` uses Ultralytics tracking with `bytetrack_custom.yaml`, selected COCO classes, and a hard-coded polygon mask. Trajectory scripts derive bounding-box center coordinates. Additional scripts inspect sampled detections, gaps, track durations, class summaries, camera motion, and plots. Parameters differ between scripts (for example default versus custom tracker, `imgsz=1280`, confidence thresholds, poster masking); no finalized fair-comparison configuration exists. No ground-truth boxes, identities, trajectories, or risk labels are documented.

Existing local outputs include annotated MP4s, CSVs, plots, and sampled frames. They are ignored by Git and cannot be counted or inspected in the current dependency-free environment. Their existence is evidence of previous local processing, not a verified performance result. No detection, tracking, trajectory, or risk metrics against ground truth are recorded.

### Experiment 2 — SAM 2.1

**Status: NOT STARTED.** No SAM scripts, configs, checkpoints, prompts, masks, or outputs were found. Point-prompt initialization and video mask propagation are the planned method. Determine suitable pretrained/adaptation procedure and category handling before implementation; do not presume model training is required.

## Training history and configuration

No model training history, training dataset, fine-tuning configuration, seeds, or trained checkpoint is documented. A YOLO weights file is present locally, and code calls it for inference. This must not be described as project training. SAM training/adaptation status is not started/unknown.

## Evaluation and results

No verified quantitative results are recorded. Required annotations have not been located/documented. Detection metrics (precision, recall, mAP), tracking metrics (IDF1, HOTA, MOTA, identity switches), trajectory metrics (ADE/FDE), and collision-risk metrics (precision, recall, F1, false-alarm rate, lead time) are pending and must only be computed when suitable ground truth exists. Pixel-space trajectories alone do not establish physical speed or collision risk; calibration/geometry and risk labels/definitions remain outstanding.

## Decisions and known issues

- Exactly two experimental approaches are in scope; no additional approach without researcher approval.
- Preserve existing scripts and outputs; audit before consolidating.
- Dataset provenance and video readability are unverified because required decoder dependencies are unavailable in the active environment.
- Hard-coded poster polygon in tracking/trajectory scripts and inconsistent configurations may affect reproducibility and must be explicitly assessed for fair comparison.
- A fixed `FPS = 59` appears in analysis scripts, but actual source-video FPS could not be verified. Do not use it as a confirmed property until metadata is decoded.
- Current scripts are standalone and use relative paths; dependency versions are unpinned.
- No labeled ground truth, collision event definitions, calibration, or prediction horizon has been identified.
- `.gitignore` excludes `data/*`, `results/*`, and `*.pt`, so source video, outputs, and YOLO weights are absent from GitHub by design.

## Current task status

| Task | Status | Evidence / next action |
|---|---|---|
| YOLO/ByteTrack prototype | IN PROGRESS | Scripts and local outputs exist; pin configuration and validate in a provisioned environment. |
| SAM 2.1 approach | NOT STARTED | Design point-prompt and propagation protocol after dataset audit. |
| Dataset provenance, integrity, metadata, annotations audit | IN PROGRESS | MP4 file and signature observed; install/provision decoder or use suitable environment; verify metadata and inspect labels/source. |
| Fair shared evaluation protocol | NOT STARTED | Define categories, time windows, collision-risk labels/thresholds, horizons, and metrics based on available data. |
| Collision-risk estimation | NOT STARTED | Define scientifically justified conflict/risk formulation and required calibration/ground truth. |
| Training/adaptation plan | IN PROGRESS | No training has started. Decide pretrained inference versus adaptation/fine-tuning only after data/annotation and task audit. |
| Reproducible environment/config | NOT STARTED | Pin dependencies and record model/checkpoint provenance and parameters. |

## Planned next steps before training

1. Provision the project dependencies in an isolated environment and verify the MP4 by decoding it; record codec, FPS, frame count, dimensions, duration, and checksum.
2. Establish video provenance/license and locate any available annotations/labels; inspect representative frames and identify corruption, scene coverage, categories, and usable observation windows.
3. Audit and reconcile the existing script configurations (including class set, polygon masking, tracker thresholds, and the hard-coded 59 FPS assumption) without overwriting prior outputs.
4. Write a shared evaluation protocol: categories, sample/window selection, risk definition, horizons, coordinate/calibration needs, ground-truth requirements, and applicable metrics.
5. Document separate methodology for pretrained YOLO inference/adaptation and SAM 2.1 prompt-based propagation/adaptation, with model versions/checkpoints, compute needs, parameters, and reproducibility settings.
6. Present the completed dataset audit and training/adaptation plan to the researcher. Do not launch a training run before that review.

## References

No papers or external dataset references are currently recorded in repository materials. Add verified primary references and the dataset citation during provenance/methodology work; do not invent citations.

## Git history and synchronization

Latest observed commit: `b19e4ba` (2026-12-08), “Refactor detection and tracking scripts; add analysis tools for tracking quality and motion.” Earlier commits: `999b6e1` (YOLO/ByteTrack tracking), `19ba094` (OpenCV video processing), `1a8e8c6` (frame extraction), `a110c9f` (dependencies and ignore rules), `37443c4` (initial structure/documentation). At audit start, local `main` matched `origin/main` and worktree was clean. This session adds the initial permanent research instructions and log; synchronization will be recorded after commit/push verification.

## 2026-12-09 session update

- Added this permanent `AGENTS.md` and initialized `PROJECT_LOG.md` from repository and local artifact inspection.
- Verified the current `main` initially matched `origin/main` at `b19e4ba`, with a clean worktree. No source code, dataset, weights, or generated outputs were changed.
- Verified local dataset file path and byte size plus MP4 container signature only. Video decode and artifact-content inspection remain unverified because Python 3.13.13 has none of the declared project dependencies installed (`cv2`, NumPy, Pandas, Matplotlib, Ultralytics, Torch, SAM package absent).
- No training or inference was started. No experimental result was generated or claimed.
- Documentation review: `git diff --check` passed after removing trailing whitespace. Committed and pushed as `4fdf5e9` (`Document research protocol and project status`); `origin/main` verified at the same commit.

## 2026-12-09 repository reconciliation and Gemini handoff

- User requested a read-only-first audit, safe local/remote reconciliation, publication of reviewed project documentation, and a fact-grounded `RESEARCH_HANDOFF_FOR_GEMINI.md`.
- Audit began with a clean tracked worktree on `main`; `git fetch origin` succeeded. Local `HEAD` and `origin/main` were equal at `2d361c0a31f8f2009248620e157f628fb6343f73` (0 ahead, 0 behind); no divergent or remote-only commits were found.
- Preserved ignored inventory: `data/intersection_video.mp4` (20,117,736 bytes; SHA-256 `0872DD2F266C3D08080ABBC9EE995FBA133B57D43DD0445A25A0E28C22CC7DB0`) and `data/main.py`; `yolo11n.pt` (5,613,764 bytes); 78 files under `results/` totaling 741,793,140 bytes (11 CSV, 56 JPG, 6 PNG, 5 MP4). Data, weights, frames, analyses, and rendered videos remain ignored and unmodified.
- Code review confirms pretrained YOLO inference, Ultralytics ByteTrack tracking, centroid trajectory export, sampled detection auditing, track-gap/duration summaries, and ORB affine camera-motion analysis. Scripts contain inconsistent configurations, including stock/custom tracker and masked/unmasked variants; `bytetrack_custom.yaml` sets a 60-frame buffer. No SAM implementation, collision-risk calculation, ground-truth evaluation, split, or documented metric result is present in tracked sources.
- Created `RESEARCH_HANDOFF_FOR_GEMINI.md` from tracked documentation/configuration/source evidence. Unknown provenance/license and annotation availability, missing verified video metadata, unpinned dependencies, absent model-weight provenance, and no validated risk results are explicitly marked unknown or undocumented.
- Validation: reviewed Markdown claims against repository evidence and ran `git diff --check`. No project scripts, inference, training, or tests were run; no runtime result is claimed.
- Only `PROJECT_LOG.md` and `RESEARCH_HANDOFF_FOR_GEMINI.md` are candidates for staging. Ignored data, weights, generated outputs, and unrelated files are excluded. Commit/push and remote verification state will be recorded after synchronization.


## 2026-12-27 IDD Temporal Test Part II schema audit

- Audited the ZIP central directory at `C:\Users\Gaura\Favorites\Downloads\idd_temporal_test_2.zip` without extracting files. It contains 20,840 entries (669 directories, 20,171 `.jpeg` files), 651 sequence directories across 17 groups. 650 sequences contain 31 images and one contains 21.
- Observed two image filename patterns: numeric frame names and one `<sequence-id>_leftImg8bit.jpeg` name per sequence. ZIP order is not chronological. Numeric IDs can be sorted within a sequence, but the anchor image's temporal position is not proven.
- `ZipFile.testzip()` returned `None`. Three JPEGs were decoded and verified from ZIP bytes in memory using Pillow; each was 1920x1080 RGB. No extraction or dataset writes occurred. The ZIP contains no non-JPEG files, so annotation/metadata files are absent from the archive; external files have not been located. Timestamp availability, sampling interval, continuity, identity consistency, and ground-truth tracking IDs remain unverified.
- Updated `PROJECT_STATUS.md` with these findings and a loader-only next step. No project scripts, model inference, training, or tests were run. No result or performance claim is made.
- Documentation validation and synchronization follow in this commit. Dataset remains outside the repository.


## 2026-12-27 IDD Temporal manifest implementation

- Added `src/dataset/idd_temporal.py` with path parsing for numeric frame JPEGs and sequence-id `_leftImg8bit.jpeg` anchors, plus deterministic sequence-local ordering and ZIP path manifest generation. Anchor records have `frame_id=None` and an explicit flag; no timestamp, continuity, identity, or annotation is inferred. The module reads only ZIP member paths and never extracts files.
- Added five focused unit tests in `tests/test_idd_temporal.py` for both naming forms, unsupported paths, ordering, and manifest generation without extraction. Command: `python -m unittest tests.test_idd_temporal -v` — 5 tests passed.
- Read-only smoke command called `build_manifest()` on the local ZIP and confirmed 20,171 records, 17 groups, 651 sequences, 19,520 numeric frame paths, and 651 anchor records; sequence counts were 31 for 650 sequences and 21 for one. It read member names only; no archive files were extracted or changed.
- `git diff --check` passed. No detector/tracker scripts, inference, training, performance evaluation, or general project test suite was run.
- Dataset ZIP is external and was not staged. Commit/push and remote verification follow.


## 2026-12-27 frame-based pipeline task started

- User designated IDD Temporal Test Part II as development data; it is not an independent final test set. A separate dataset is planned for final evaluation.
- Objective: add in-memory ZIP image iteration, then a configurable YOLO11n + ByteTrack sequence runner and local CSV/visual outputs while preserving video scripts. First inspect separate labels/metadata; do not claim metrics without suitable ground truth.
- Starting state: clean `main` at `db1fb4d`, aligned with `origin/main`. Existing manifest indexes paths only; existing detector/tracker scripts are hard-coded video scripts.
- Current constraints: keep the ZIP outside Git and unmodified; start with reader and metadata audit, and proceed only where runtime dependencies/weights permit honest verification.


## 2026-12-27 in-memory frame reader and pipeline blocker

- Extended `src/dataset/idd_temporal.py` with `iter_sequence_frames()`: filters by optional group/sequence, reads image bytes from ZIP directly into Pillow RGB images, orders numeric frames and anchor explicitly, and raises a clear error on invalid image bytes. Group/sequence identifiers in each record make sequence-boundary changes explicit to the consumer; no temporal continuity or identity is implied.
- Added two tests for in-memory ordering/decoding and invalid image handling. Ran `python -m unittest tests.test_idd_temporal -v`: 7 tests passed.
- Read-only smoke command iterated the first three frames from local group `00134`, sequence `244765`; observed frame IDs 1773, 1774, 1775, all 1920x1080. Nothing was extracted or written to the dataset ZIP.
- Checked import availability: Pillow present; `ultralytics` and `cv2` absent. No local `yolo11n.pt` exists in the repository root. Therefore frame-based YOLO/ByteTrack inference and annotated/CSV output generation are blocked in this environment. No detector, tracker, or performance claims are made.
- ZIP inventory has images only. In the Downloads directory, matching local items were the ZIP and two PDFs, not annotation/metadata packages. External official labels remain unverified.
- Updated status accordingly. No training, tuning, model inference, or metric evaluation was run. `git diff --check` and commit/push status recorded after review.


## 2026-12-27 IDD object detection stage started

- User confirmed the next objective is detecting objects in the frame data. Current environment inspection found Python 3.13.13 without torch, ultralytics, or OpenCV and no local model weights.
- Plan: add a configurable pretrained YOLO frame detection CLI with CSV and annotated frame outputs, keeping optional runtime imports so dataset tests still run. Run focused tests and command validation; report inference as blocked until dependencies and weights are present.


## 2026-12-27 configurable frame detection entry point

- Added `src/detect_idd_frames.py`, a configurable YOLO detection CLI that consumes the in-memory ZIP frame iterator and writes per-sequence annotated JPEGs plus a `detections.csv` containing sequence/frame identifiers, predicted class/confidence, and bounding boxes/centers. It accepts ZIP, weights, output directory, group/sequence filters, confidence, image size, and frame limit. Existing video scripts/results were not modified.
- `python -m src.detect_idd_frames --help` passed. Python compilation passed for the new CLI and ZIP reader. `python -m unittest tests.test_idd_temporal -v` passed (7 tests).
- Attempted one-frame inference on group `00134`, sequence `244765`; it stopped before model loading because `ultralytics` is not installed. Earlier environment probe also found no `torch` or `cv2`, and no local `yolo11n.pt`. No detections/annotations were generated.
- No separate label package was found in the dataset ZIP; local Downloads contained only the ZIP and two PDFs matching the dataset context. Detection accuracy cannot be measured from currently verified files.
- User clarified desired end state: process dataset image sequences through the project pipeline and produce new results alongside previous video outputs. Current CLI covers detection output only; ByteTrack integration and runtime execution remain pending dependency/model availability.


## 2026-12-27 YOLO + ByteTrack smoke attempt

- Located the `intersection` Conda environment (Python 3.10.20, PyTorch 2.14.1+cpu, Ultralytics 8.4.226, OpenCV and Pillow available). No model weights file exists in the repository.
- Extended the configurable IDD frame CLI to call Ultralytics tracking with the existing custom ByteTrack YAML, export track IDs, and reset available tracker instances when group/sequence changes. Updated model loading to allow Ultralytics to resolve/download the official `yolo11n.pt` asset by model name.
- Attempted a 2-frame smoke run on group `00134`, sequence `244765`, at image size 640, output `results/idd_smoke_tmp`. The command remained running during model initialization/download and was interrupted before producing verified outputs. No full inference or replacement of old results occurred.
- Conda environment package inspection succeeded. Official model page states YOLO11 pretrained weights download from Ultralytics assets on first use; source reference: https://github.com/ultralytics/assets/releases/download/v8.3.0/yolo11n.pt. Download completion and model provenance on disk are not yet verified.
- Old results remain untouched. The separate IDD results folder has no verified outputs. Tests/docs and Git synchronization remain to be checked for this partial stage.
