
import cv2
import numpy as np
import pandas as pd
import os
from ultralytics import YOLO

# 1. Load model
model = YOLO("yolo11n.pt")

# 2. Road-user classes
road_user_classes = [0, 1, 2, 3, 5, 7, 16, 17, 18, 19]

# 3. Input video
video_path = "data/intersection_video.mp4"

# 4. Output directory
output_dir = "results/detection_audit"
os.makedirs(output_dir, exist_ok=True)

cap = cv2.VideoCapture(video_path)

if not cap.isOpened():
    raise RuntimeError("Could not open input video")

total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

# 5. Select 20 evenly distributed frames
sampled_frames = np.linspace(
    0,
    total_frames - 1,
    20,
    dtype=int
)

audit_records = []

# 6. Process selected frames
for frame_number in sampled_frames:

    cap.set(cv2.CAP_PROP_POS_FRAMES, int(frame_number))

    ret, frame = cap.read()

    if not ret:
        print(f"Could not read frame {frame_number}")
        continue

    # Run detection only, not tracking
    results = model.predict(
        frame,
        classes=road_user_classes,
        imgsz=1280,
        conf=0.25,
        iou=0.50,
        max_det=300,
        verbose=False
    )

    result = results[0]

    # Save original frame
    original_path = os.path.join(
        output_dir,
        f"frame_{frame_number}_original.jpg"
    )

    cv2.imwrite(original_path, frame)

    # Save annotated frame
    annotated_frame = result.plot(
     line_width=2,
     font_size=0.5,
     labels=True,
     conf=True
    )

    annotated_path = os.path.join(
        output_dir,
        f"frame_{frame_number}_detected.jpg"
    )

    cv2.imwrite(annotated_path, annotated_frame)

    # Count detections by class
    counts = {}

    if result.boxes is not None:
        class_ids = result.boxes.cls.int().cpu().tolist()

        for class_id in class_ids:
            class_name = model.names[class_id]
            counts[class_name] = counts.get(class_name, 0) + 1

    # Store detection statistics
    record = {
        "frame": int(frame_number),
        "total_detections": sum(counts.values())
    }

    for class_name in model.names.values():
        if class_name in [model.names[i] for i in road_user_classes]:
            record[class_name] = counts.get(class_name, 0)

    audit_records.append(record)

    print(
        f"Frame {frame_number}: "
        f"{sum(counts.values())} detections"
    )

cap.release()

# 7. Save detection statistics
audit_df = pd.DataFrame(audit_records).fillna(0)

csv_path = os.path.join(
    output_dir,
    "detection_audit.csv"
)

audit_df.to_csv(csv_path, index=False)

print("\nDetection audit completed!")
print("Sampled frames:", len(audit_df))
print("Results saved in:", output_dir)
print("CSV saved at:", csv_path)
