# Project Status

## Current state (2026-12-27)

The repository contains an existing YOLO11n + ByteTrack video prototype and analysis scripts. This is not yet a collision-risk prediction system: no future-trajectory model, risk estimator, ground-truth evaluation, or validated results are present. The repository also has a separate planned SAM 2.1 comparison documented in `AGENTS.md`; the new IDD work should fit the existing two-approach scope.

## Repository audit

- `src/detect_road_users.py` performs pretrained YOLO inference on hard-coded `data/intersection_video.mp4`, writes annotated video, and selects COCO classes for people, vehicles, and several animals. It does not export detections.
- `src/track_road_users.py` runs persistent Ultralytics tracking using `bytetrack_custom.yaml`, applies a hard-coded poster mask, and writes annotated video.
- `src/extract_trajectories.py` and `src/extract_trajectories_buffer60.py` track video and export frame index, track ID, class, box, center, and confidence. The first uses stock ByteTrack; the second uses custom ByteTrack and poster masking. Both use script-relative hard-coded paths and do not include sequence ID or timestamps.
- Other scripts cover frame extraction, visualization, track-gap/quality analysis, class analysis, detection audits, and camera motion. They are standalone; full behavior and outputs were not executed during this audit.
- `main.py` is an OpenCV video viewer. `requirements.txt` lists unpinned dependencies. Existing code uses relative paths and differs in thresholds, tracker configuration, and masking.
- No dataset adapter, future-trajectory prediction, collision-risk estimation, or ground-truth evaluation implementation was found.
- Git was clean on `main`, aligned with `origin/main` at `d8ceb83` before this status update.

## IDD Temporal Test Part II archive inspection

Inspected ZIP central directory at `C:\Users\Gaura\Favorites\Downloads\idd_temporal_test_2.zip` without extracting or changing source files. Archive is about 8.4 GB, has 20,840 entries, and `ZipFile.testzip()` returned no corrupt member. All 20,171 files with extensions are `.jpeg`; 669 entries are directory entries. Paths are under `idd_temporal_test_2/<numeric-looking-group>/<numeric-looking-sequence>_leftImg8bit/`. One sequence directory includes a basename-style JPEG and zero-padded numeric JPEG names. The observed listing order is not chronological, so a loader must explicitly sort parsed frame identifiers and handle the basename case deliberately.

This is archive-layout evidence only. Annotation formats, labels, metadata, exact sequence/frame counts, timestamp availability, image readability/dimensions, temporal continuity, identity consistency, and tracking IDs remain unknown. No images were extracted or decoded, and no labels were identified from the filename suffix inventory. Do not assume identity supervision exists. Dataset remains reserved for schema and integration checks only; do not train, tune, select models, or make performance claims on it.

## Pipeline mapping and next implementation plan

1. Finish read-only schema inspection: aggregate every sequence directory and filename pattern; inspect official dataset documentation and identify annotations/metadata within the archive or accompanying package. Decode a small, explicitly selected sample in memory only if needed, without modifying the archive.
2. Record verified image dimensions, ordering rules, annotation availability, temporal semantics, and sequence boundaries. Establish whether labels support detection, identity tracking, or same-object temporal supervision.
3. Implement a small dataset manifest/loader adapter matching the verified structure, with sequence-local frame ordering and no fabricated timestamps. Smoke-test loading only on this held-out test set.
4. Adapt existing YOLO/ByteTrack pipeline to consume sequence frames with tracker reset at sequence boundaries; preserve current video path behavior and scripts. Export sequence-scoped IDs, boxes, confidence, and frame identifiers.
5. Add trajectory cleaning and constant-velocity/constant-acceleration baselines only after confirming identity-consistent history/future observations on a permitted development split. Keep collision risk as a separate, explicitly labeled heuristic or supervised task depending on ground truth.
6. Use separate training/validation data for all model development and threshold selection. Keep Test Part II for file/schema/integration checks and final evaluation only.

## Validation and synchronization

- Verified: repository source and guidance files were read; ZIP archive index and member integrity were inspected; no archive extraction occurred.
- Not run: project scripts, image decoding, model inference, or tests. No experimental result is claimed.
- `PROJECT_STATUS.md` is a new local status artifact. It has not been committed or pushed.
