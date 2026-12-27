# Project Status

## Current state (2026-12-27)

The repository contains an existing YOLO11n + ByteTrack video prototype and analysis scripts. The IDD ZIP adapter can now decode selected frames in memory; frame-based detection/tracking has not yet completed. The active base Python lacks inference dependencies, but a separate `intersection` Conda environment has compatible Python 3.10, PyTorch, Ultralytics, and OpenCV. The first model initialization/download smoke attempt did not finish and was interrupted; no outputs were verified. This is not yet a collision-risk prediction system: no future-trajectory model, risk estimator, ground-truth evaluation, or validated results are present. The repository also has a separate planned SAM 2.1 comparison documented in `AGENTS.md`; the new IDD work should fit the existing two-approach scope.

## Repository audit

- `src/detect_road_users.py` performs pretrained YOLO inference on hard-coded `data/intersection_video.mp4`, writes annotated video, and selects COCO classes for people, vehicles, and several animals. It does not export detections.
- `src/track_road_users.py` runs persistent Ultralytics tracking using `bytetrack_custom.yaml`, applies a hard-coded poster mask, and writes annotated video.
- `src/extract_trajectories.py` and `src/extract_trajectories_buffer60.py` track video and export frame index, track ID, class, box, center, and confidence. The first uses stock ByteTrack; the second uses custom ByteTrack and poster masking. Both use script-relative hard-coded paths and do not include sequence ID or timestamps.
- Other scripts cover frame extraction, visualization, track-gap/quality analysis, class analysis, detection audits, and camera motion. They are standalone; full behavior and outputs were not executed during this audit.
- `main.py` is an OpenCV video viewer. `requirements.txt` lists unpinned dependencies. Existing code uses relative paths and differs in thresholds, tracker configuration, and masking.
- An IDD Temporal ZIP manifest and in-memory image iterator exist at `src/dataset/idd_temporal.py`. A configurable pretrained YOLO + ByteTrack frame CLI exists at `src/detect_idd_frames.py`; it can write per-frame annotated JPEGs and a sequence-scoped prediction CSV when runtime dependencies and weights are available. Runtime inference has not yet been verified. Existing video workflows remain unchanged. Future-trajectory prediction, collision-risk estimation, and ground-truth evaluation remain unimplemented.
- Git was clean on `main`, aligned with `origin/main` at `d8ceb83` before this status update.

## IDD Temporal Test Part II archive inspection

Inspected ZIP at `C:\Users\Gaura\Favorites\Downloads\idd_temporal_test_2.zip` without extracting or changing source files. The archive is about 8.4 GB and contains 20,840 entries: 669 directory entries and 20,171 files, all `.jpeg`. `ZipFile.testzip()` returned no corrupt member. Files are grouped under `idd_temporal_test_2/<5-digit group>/<sequence-id>_leftImg8bit/`: 651 sequence directories across 17 group directories. 650 sequences contain 31 JPEGs each; one contains 21. File names have two patterns: 19,520 zero-padded numeric `<frame-number>.jpeg` names and 651 `<sequence-id>_leftImg8bit.jpeg` names. ZIP listing order is not chronological. Numeric frame identifiers can be sorted within each sequence; the sequence-id basename image must be explicitly interpreted as the sequence anchor (its exact position in time is not established by this audit).

Decoded and verified three JPEGs directly from ZIP bytes in memory using Pillow; all were 1920x1080 RGB JPEGs. No extraction or writes to the source archive occurred. The ZIP contains no non-JPEG files, so it provides no annotation or metadata files internally. The local Downloads inspection found the ZIP and two PDFs, but no separate annotation package; external official annotations/metadata have not been located or verified. Filenames do not establish timestamps, frame sampling interval, continuous capture, identity consistency, or ground-truth tracking IDs. Do not infer these or treat numeric order as proof of continuity. Dataset remains reserved for schema and integration checks only; do not train, tune, select models, or make performance claims on it.

## Pipeline mapping and next implementation plan

1. Finish read-only schema inspection: aggregate every sequence directory and filename pattern; inspect official dataset documentation and identify annotations/metadata within the archive or accompanying package. Decode a small, explicitly selected sample in memory only if needed, without modifying the archive.
2. Record verified image dimensions, ordering rules, annotation availability, temporal semantics, and sequence boundaries. Establish whether labels support detection, identity tracking, or same-object temporal supervision.
3. Implement a small dataset manifest/loader adapter matching the verified structure, with sequence-local frame ordering and no fabricated timestamps. Smoke-test loading only on this held-out test set.
4. Adapt existing YOLO/ByteTrack pipeline to consume sequence frames with tracker reset at sequence boundaries; preserve current video path behavior and scripts. Export sequence-scoped IDs, boxes, confidence, and frame identifiers.
5. Add trajectory cleaning and constant-velocity/constant-acceleration baselines only after confirming identity-consistent history/future observations on a permitted development split. Keep collision risk as a separate, explicitly labeled heuristic or supervised task depending on ground truth.
6. Use separate training/validation data for all model development and threshold selection. Keep Test Part II for file/schema/integration checks and final evaluation only.

## Validation and synchronization

- Verified: repository guidance, status/log, README, and relevant scripts were read; full ZIP central directory was inventoried; ZIP integrity check passed; three in-memory JPEG decode/verification checks passed. No extraction occurred.
- Not run: project scripts, model inference, training, or tests. No experimental result is claimed.
- Documentation updates are pending review/commit/push.
