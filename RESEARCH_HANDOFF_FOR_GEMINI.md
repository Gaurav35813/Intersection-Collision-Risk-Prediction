# Research Handoff for Gemini

## 1. Project title and purpose

**Title:** Intersection Collision Risk Prediction Using Computer Vision.

The repository aims to investigate whether road-user localization and temporal tracking in intersection video can support prediction of potential collision conflicts. The README describes detection/tracking, trajectory analysis, speed estimation, conflict points, and risk estimation as intended project functions. The inspected code does not implement collision-risk prediction yet (`README.md`; `PROJECT_LOG.md`, “Problem statement”).

## 2. Research problem and motivation

**Documented facts:** The research objective in `AGENTS.md` is to compare exactly two approaches under matched videos, categories, observation windows, risk definitions, prediction horizons, and evaluation conditions: (1) YOLO11n detection with ByteTrack, bounding-box centroids, trajectory and interaction analysis; and (2) SAM 2.1 point-prompted segmentation with video-mask propagation, mask centroids, and the same downstream analysis. The project log says there are no comparison results or implemented risk calculations (`AGENTS.md`, “Research objective” and “Method and comparison”; `PROJECT_LOG.md`, “Objectives and research questions”).

**Reasonable interpretation:** A comparison could reveal whether localization and tracking differences affect downstream risk prediction. This is a research motivation, not an established result.

## 3. Research objectives and scope

- Develop the YOLO11n + ByteTrack and SAM 2.1 point-prompted segmentation/tracking approaches, then compare them with matched downstream definitions and evaluation conditions (`AGENTS.md`).
- Separate detection/tracking from risk calculations and evaluation. Evaluate only when suitable ground truth exists (`AGENTS.md`, “Method and comparison”).
- Do not add an experimental approach without researcher permission (`AGENTS.md`).
- No common final protocol, risk definition, prediction horizon, category set, or matched observation-window selection has been documented (`PROJECT_LOG.md`, “Decisions and known issues”).

## 4. System architecture and processing pipeline

The repository is a collection of standalone Python scripts, not a unified orchestrated pipeline. Paths below are repository-relative.

1. **Input video:** scripts refer to `data/intersection_video.mp4`. The source is local and ignored by Git; provenance and licensing are unknown (`PROJECT_LOG.md`, “Dataset audit”).
2. **Detection:** `src/detect_road_users.py` loads `yolo11n.pt`, uses `YOLO.predict`, filters selected COCO class IDs, and writes annotated video to `results/`.
3. **Tracking and trajectories:** `src/track_road_users.py` uses `YOLO.track` with `bytetrack_custom.yaml`, selected classes, and a hard-coded poster polygon mask. `src/extract_trajectories.py` and `src/extract_trajectories_buffer60.py` export box coordinates, class, confidence, frame, track ID, and bounding-box center (`center_x`, `center_y`) to CSV.
4. **Analyses:** `src/audit_detection.py` samples 20 evenly spaced frames and writes detection counts and annotated/original images. `src/analyze_tracking.py`, `src/analyze_track_gaps.py`, `src/diagnose_track_gaps.py`, `src/inspect_short_tracks.py`, `src/class_tracking_analysis.py`, and `src/plot_tracking_quality.py` compute or visualize descriptive tracking statistics. `src/camera_motion_analysis.py` estimates frame-to-frame affine motion from ORB feature matches; `src/analyze_cumulative_motion.py` plots accumulated translations.
5. **Visualization and frame extraction:** `src/visualize_trajectories.py`, `src/single_object_trajectory.py`, and `src/extract_frames.py` visualize trajectories, inspect one track, and extract frames.

The tracked tree contains no SAM module, shared risk-analysis module, application integration, or automated experiment runner. See each named source file for implementation details.

## 5. Methods and algorithms actually implemented

### YOLO detection and ByteTrack

- `src/detect_road_users.py` uses Ultralytics `YOLO("yolo11n.pt")` and calls `model.predict` per frame with classes `[0, 1, 2, 3, 5, 7, 16, 17, 18, 19]`, `imgsz=1280`, `conf=0.25`, `iou=0.50`, and `max_det=300`. It writes annotated video. This is inference, not training.
- `src/track_road_users.py` calls `model.track` with `persist=True`, `tracker="bytetrack_custom.yaml"`, the same class list, `imgsz=1280`, `conf=0.20`, `iou=0.50`, and `max_det=300`. It masks polygon vertices `(650,230)`, `(745,230)`, `(745,300)`, `(650,300)` before tracking.
- `bytetrack_custom.yaml` sets tracker type `bytetrack`, `track_high_thresh: 0.25`, `track_low_thresh: 0.10`, `new_track_thresh: 0.25`, `track_buffer: 60`, `match_thresh: 0.8`, and `fuse_score: True`.
- `src/extract_trajectories.py` instead uses the stock `bytetrack.yaml`, no polygon mask, and exports box centroids and tracking metadata. `src/extract_trajectories_buffer60.py` uses the custom config and polygon mask. These are non-matched variants; their outputs should not be treated as a controlled comparison.
- `src/audit_detection.py` applies the detection-only configuration to 20 evenly spaced frames based on the video frame count.

### Descriptive tracking and motion analysis

- `src/analyze_tracking.py` calculates observation counts, first/last frame, duration using a hard-coded 59 FPS, missing-frame count, maximum gap, and observation coverage from `results/trajectories.csv`.
- `src/analyze_track_gaps.py` finds gaps of at least five frames and converts them to seconds using 59 FPS.
- `src/camera_motion_analysis.py` detects ORB features, cross-check matches with Hamming distance, retains up to 500 matches, and estimates an affine partial transform with RANSAC and a 3-pixel reprojection threshold. It writes pixel displacement, rotation, scale, match, and inlier fields.

These analyses are code-derived behavior, not validated performance findings. The 59 FPS constant is not verified video metadata (`PROJECT_LOG.md`, “Decisions and known issues”).

### SAM 2.1

SAM 2.1 point-prompted initialization and video-mask propagation are specified as the planned second approach. No implementation, prompt records, checkpoints, configs, masks, or outputs are present in the tracked project (`PROJECT_LOG.md`, “Experiment 2 — SAM 2.1”).

## 6. Data and experiment inventory

- A local source file named `data/intersection_video.mp4` is recorded as 20,117,736 bytes, with SHA-256 `0872DD2F266C3D08080ABBC9EE995FBA133B57D43DD0445A25A0E28C22CC7DB0` (`PROJECT_LOG.md`, “Dataset audit” and 2026-12-09 reconciliation update). It is ignored and not part of the public repository.
- Dataset name, provenance, capture scene/date, license, source link, annotation availability, and completeness: **Not documented in the repository.**
- Video decoding/readability and verified codec, frame rate, frame count, dimensions, and duration: **Not documented as verified in the repository.** The project log reports only an MP4 container signature and inability to decode in the prior environment.
- Data splits, train/validation/test partitions, labeled samples, and preprocessing record: **Not documented in the repository.** Scripts show some preprocessing choices, including poster masking in selected tracking scripts and sampled-frame extraction, but no unified protocol.
- Local ignored artifacts were inventoried during the 2026-12-09 reconciliation: `yolo11n.pt` (5,613,764 bytes) and 78 files in `results/` (11 CSV, 56 JPG, 6 PNG, 5 MP4; 741,793,140 bytes total). Generated artifacts are not published and their contents were not treated as verified empirical results.
- Checkpoint provenance, exact Ultralytics/model version, license basis for video/weights, and checkpoint checksum: **Not documented in the repository.**

## 7. Evaluation design and metrics actually present

No ground-truth boxes, identities, trajectories, collision events, risk labels, or calibration data are documented. There is no implemented ground-truth evaluation protocol.

Code computes descriptive quantities such as track counts, track duration, frame gaps, coverage, detection counts on sampled frames, and feature-motion estimates. These are not precision/recall, mAP, IDF1, HOTA, MOTA, ADE/FDE, collision-risk precision/recall/F1, false-alarm rate, or lead-time evaluation. Such metrics are listed as possible metrics subject to annotations in `AGENTS.md`, not as completed evaluations.

Matched risk definitions, prediction horizons, observation windows, evaluation samples, and thresholds: **Not documented in the repository.**

## 8. Observed results

**No verified empirical performance results are documented.** Local output files exist but were not treated as results because their run provenance and validity are not recorded. No exact detection, tracking, trajectory-prediction, or collision-risk metric value with a verified supporting run log is available in tracked project materials (`PROJECT_LOG.md`, “Evaluation and results”). Do not report a success rate or claim collision prediction has been demonstrated.

## 9. Completed work, planned work, limitations, and unknowns

### Completed (repository evidence)

- YOLO detection and ByteTrack tracking prototypes exist (`src/detect_road_users.py`, `src/track_road_users.py`).
- Bounding-box centroid trajectory export and descriptive audit/analysis scripts exist (files listed in Sections 4–5).
- Repository research scope and constraints are documented in `AGENTS.md` and `PROJECT_LOG.md`.

### Planned or in progress

- Audit the source video, provenance, licensing, annotations, and metadata.
- Resolve script configuration differences and establish a shared protocol.
- Decide and document pretrained inference/adaptation/fine-tuning rationale separately for each approach before any training/adaptation run.
- Implement SAM 2.1 point prompts and video propagation, then implement downstream interaction/risk calculation and evaluation when labels permit.
- Validate environment and reproducibility details (`PROJECT_LOG.md`, “Planned next steps before training”).

### Limitations and known issues

- No collision-risk calculation or validation is implemented.
- YOLO scripts vary in tracker configuration, confidence settings, and poster masking. A hard-coded poster polygon may affect results.
- Analysis scripts use an unverified 59 FPS assumption.
- Dependencies in `requirements.txt` are unpinned.
- Model weight provenance and environment/runtime versions for previous local artifacts are unknown.
- The dataset and labels remain unaudited; physical speed/risk cannot be inferred from pixel trajectories alone without suitable calibration/geometry and risk labels (`PROJECT_LOG.md`, “Evaluation and results”).

### Unknowns

- Dataset source, license, scene/date, privacy conditions, and annotation rights.
- Video integrity/readability and verified metadata.
- Annotation existence and suitability for detection, tracking, trajectory, or risk evaluation.
- Appropriate categories, risk definition, prediction horizon, sample windows, and thresholds.
- Model/checkpoint provenance, exact software versions, hardware, seeds, and prior run commands.
- Whether any local generated outputs correspond to complete, reproducible runs.

## 10. Reproducibility

- Declared dependencies (`requirements.txt`): `opencv-python`, `numpy`, `pandas`, `matplotlib`, `ultralytics`, `streamlit`. Versions are not pinned.
- Scripts use relative paths and are intended to be run from the repository root; there is no documented unified command or CLI. Individual source files show their inputs, parameters, and output paths.
- Tracker settings are recorded in `bytetrack_custom.yaml`; scripts also reference Ultralytics' `bytetrack.yaml`.
- Seeds, hardware, CUDA/runtime versions, exact Python package versions, and repeat-run procedure: **Not documented in the repository.**
- The prior log records that the active Python 3.13.13 environment lacked the declared runtime dependencies; this handoff session did not run project scripts, inference, training, or tests (`PROJECT_LOG.md`, 2026-12-09 session update).

## 11. Relevant project references

- Research constraints: `AGENTS.md`.
- Status, dataset audit, issues, and next steps: `PROJECT_LOG.md`.
- Project overview: `README.md`.
- Dependencies and tracker parameters: `requirements.txt`, `bytetrack_custom.yaml`.
- Detection/tracking: `src/detect_road_users.py`, `src/track_road_users.py`.
- Trajectory extraction: `src/extract_trajectories.py`, `src/extract_trajectories_buffer60.py`.
- Audits and analyses: `src/audit_detection.py`, `src/analyze_tracking.py`, `src/analyze_track_gaps.py`, `src/diagnose_track_gaps.py`, `src/inspect_short_tracks.py`, `src/class_tracking_analysis.py`, `src/plot_tracking_quality.py`, `src/camera_motion_analysis.py`, `src/analyze_cumulative_motion.py`.
- Visualization and frame processing: `src/visualize_trajectories.py`, `src/single_object_trajectory.py`, `src/extract_frames.py`.
- Repository history at audit: `2d361c0` (“Document research protocol and project status”), `b19e4ba` (“Refactor detection and tracking scripts; add analysis tools for tracking quality and motion”), `999b6e1` (“Add road user detection and ByteTrack tracking”). The local and remote `main` refs matched at `2d361c0` when fetched for this handoff task.

No literature citations or dataset citations are recorded in repository materials. Do not invent external references; citation discovery and verification remain follow-up work.

## 12. Guidance to Gemini

Write a research report grounded only in this handoff and the linked repository evidence. Distinguish implemented code from plans, code-derived behavior from verified empirical findings, and documented facts from interpretation. Do not turn plans into accomplishments, claim pretrained inference was training, fabricate results/annotations/citations, or fill unknowns with assumptions. State evidence gaps plainly and identify what must be verified before making scientific claims.
