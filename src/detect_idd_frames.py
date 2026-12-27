"""Run pretrained YOLO detection on selected IDD Temporal ZIP sequences."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path
from typing import Any

from src.dataset.idd_temporal import iter_sequence_frames


CSV_FIELDS = [
    "group_id", "sequence_id", "frame_id", "is_sequence_anchor", "track_id", "class_id",
    "class_name", "confidence", "x1", "y1", "x2", "y2", "center_x", "center_y",
]


def run_detection(
    zip_path: str,
    weights: str,
    output_dir: str,
    group_id: str | None = None,
    sequence_id: str | None = None,
    confidence: float = 0.25,
    image_size: int = 1280,
    max_frames: int | None = None,
    tracker: str = "bytetrack_custom.yaml",
) -> int:
    """Run YOLO + ByteTrack and save CSV rows plus annotated JPEGs."""
    try:
        import numpy as np
        from ultralytics import YOLO
    except ImportError as exc:
        raise RuntimeError("Detection requires numpy and ultralytics; install project runtime requirements first") from exc

    weights_path = Path(weights)
    # Ultralytics downloads official model names (for example ``yolo11n.pt``)
    # to its local cache. Explicit paths must already exist.
    if not weights_path.is_file() and weights_path.name != "yolo11n.pt":
        raise FileNotFoundError(f"YOLO weights not found: {weights_path}")
    output_root = Path(output_dir)
    output_root.mkdir(parents=True, exist_ok=True)
    model = YOLO(str(weights_path) if weights_path.is_file() else weights_path.name)
    rows: list[dict[str, Any]] = []
    saved_frames = 0
    active_sequence: tuple[str, str] | None = None
    for record, pil_image in iter_sequence_frames(zip_path, group_id, sequence_id):
        if max_frames is not None and saved_frames >= max_frames:
            break
        image = np.asarray(pil_image)
        current_sequence = (record.group_id, record.sequence_id)
        if active_sequence is not None and current_sequence != active_sequence:
            for tracker_instance in getattr(model.predictor, "trackers", []):
                tracker_instance.reset()
        active_sequence = current_sequence
        result = model.track(image, persist=True, tracker=tracker, conf=confidence, imgsz=image_size, verbose=False)[0]
        boxes = result.boxes
        if boxes is not None and len(boxes):
            coordinates = boxes.xyxy.cpu().numpy()
            classes = boxes.cls.int().cpu().numpy()
            confidences = boxes.conf.cpu().numpy()
            track_ids = boxes.id.int().cpu().numpy() if boxes.id is not None else [None] * len(boxes)
            for box, class_id, score, track_id in zip(coordinates, classes, confidences, track_ids):
                x1, y1, x2, y2 = map(float, box)
                rows.append({
                    "group_id": record.group_id,
                    "sequence_id": record.sequence_id,
                    "frame_id": "" if record.frame_id is None else record.frame_id,
                    "is_sequence_anchor": record.is_sequence_anchor,
                    "track_id": "" if track_id is None else int(track_id),
                    "class_id": int(class_id),
                    "class_name": model.names[int(class_id)],
                    "confidence": float(score),
                    "x1": x1, "y1": y1, "x2": x2, "y2": y2,
                    "center_x": (x1 + x2) / 2,
                    "center_y": (y1 + y2) / 2,
                })
        sequence_dir = output_root / record.group_id / record.sequence_id
        sequence_dir.mkdir(parents=True, exist_ok=True)
        name = "anchor" if record.is_sequence_anchor else f"{record.frame_id:07d}"
        result.save(filename=str(sequence_dir / f"{name}.jpg"))
        saved_frames += 1

    csv_path = output_root / "detections.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=CSV_FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    print(f"Processed {saved_frames} frames; saved {len(rows)} detection rows to {csv_path}")
    return saved_frames


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--zip", required=True, dest="zip_path")
    parser.add_argument("--weights", required=True)
    parser.add_argument("--output", required=True, dest="output_dir")
    parser.add_argument("--group-id")
    parser.add_argument("--sequence-id")
    parser.add_argument("--confidence", type=float, default=0.25)
    parser.add_argument("--image-size", type=int, default=1280)
    parser.add_argument("--max-frames", type=int)
    parser.add_argument("--tracker", default="bytetrack_custom.yaml")
    args = parser.parse_args()
    run_detection(**vars(args))


if __name__ == "__main__":
    main()
