# Research Project Instructions

## Research objective

Study intersection collision-risk prediction from road-user video using exactly two experimental approaches: (1) YOLO11n detection with ByteTrack tracking, bounding-box centroids, trajectory and interaction analysis; and (2) SAM 2.1 point-prompted segmentation with video mask propagation, mask centroids, and the same downstream analysis. The research question is how the two localization/tracking approaches compare for risk prediction under matched video, categories, observation windows, definitions, horizons, and evaluation conditions. Do not add experimental approaches without the researcher's permission.

## Method and comparison

- Use the same source video(s), time windows, road-user categories, risk definitions, prediction horizons, and evaluation protocol for both experiments.
- Document detector/tracker differences, model weight provenance, adaptation or fine-tuning, parameter settings, seeds where applicable, and all exclusions.
- Do not assume the methods require the same training procedure. Establish whether pretrained inference, adaptation, or fine-tuning is appropriate and document the rationale before running it.
- Keep risk calculations and evaluation separate from detection/tracking. Evaluate only when corresponding ground truth exists. Potential metrics include detection precision/recall/mAP, tracking IDF1/HOTA/MOTA/ID switches, trajectory ADE/FDE, and risk precision/recall/F1/false-alarm rate/lead time, subject to annotation availability.
- Do not fabricate observations, annotations, results, or claims. Label assumptions, code-derived facts, and verified empirical findings distinctly.

## Architecture and data

- `data/`: source videos and metadata; large source data stays untracked unless explicitly approved.
- `src/`: Python processing, detection/tracking, trajectory, audit, and analysis scripts.
- `results/`: local derived outputs; large videos and generated artifacts stay untracked unless explicitly approved.
- Root files include dependency declarations, YOLO weights (ignored by Git), tracker configuration, and project entry point.
- Treat the dataset provenance and labels as unknown until verified. Preserve source files. Record file checksums, metadata, readability, annotations, and preprocessing decisions when audited.
- Avoid absolute machine-specific paths. Keep outputs organized and configurations reproducible.

## Coding and reproducibility

- Use modular, readable Python; meaningful comments/docstrings; error handling; and only necessary dependencies.
- Preserve existing work and outputs. Avoid duplicate functionality and do not replace working implementations without a technical reason.
- Record model versions/weights, configurations, seeds, environment/dependency versions, source video identity, and output locations for each run.
- Validate the relevant pipeline and inspect generated outputs before marking any task complete. Never call pretrained inference “training.”

## GitHub synchronization

- Work on `main` unless the researcher requests otherwise. Never force-push or overwrite remote work.
- Before commit, inspect status and diff; exclude secrets, credentials, large datasets, model weights, generated videos, and unnecessary temporary files.
- When project files are changed, update `PROJECT_LOG.md`, commit with a meaningful message, push to `origin/main`, and verify the remote synchronization. Report any failure accurately.

## Mandatory continuity procedure

Before any coding or project-file modification:

1. Read this file and `PROJECT_LOG.md`.
2. Inspect the repository structure and relevant code/configuration/data/outputs.
3. Check Git status, recent history, and remote synchronization.
4. Record completed/current/incomplete work, prior issues, and the next planned task.
5. Update `PROJECT_LOG.md` with the task and objectives before code changes.

At session end, update the log with verified work, validation, current status, Git commit/push state, and next steps. Do not mark work complete without verification. Do not begin training until dataset audit and a training plan are documented and presented to the researcher.
