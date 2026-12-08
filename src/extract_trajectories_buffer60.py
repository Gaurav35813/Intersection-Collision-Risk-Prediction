import numpy as np
import cv2
import pandas as pd
from ultralytics import YOLO

# 1. Load YOLO model
model = YOLO("yolo11n.pt")

# 2. Road-user classes
road_user_classes = [0, 1, 2, 3, 5, 7, 16, 17, 18, 19]

# 3. Input video
video_path = "data/intersection_video.mp4"

cap = cv2.VideoCapture(video_path)

if not cap.isOpened():
    raise RuntimeError("Could not open input video")

# 4. Store trajectory information
trajectory_data = []

frame_number = 0

# 5. Process video frame by frame
while True:

    ret, frame = cap.read()

    if not ret:
        break
     # Mask the static poster
    poster_polygon = np.array([
     [650, 230],
     [745, 230],
     [745, 300],
     [650, 300]
    ], dtype=np.int32)

    cv2.fillPoly(frame, [poster_polygon], (0, 0, 0))

    # Run YOLO + ByteTrack
    results = model.track(
        frame,
        persist=True,
        tracker="bytetrack_custom.yaml",
        classes=road_user_classes,
        imgsz=1280,
        conf=0.20,
        iou=0.50,
        max_det=300,
        verbose=False
    )

    boxes = results[0].boxes

    # Check whether tracking IDs exist
    if boxes is not None and boxes.id is not None:

        coordinates = boxes.xyxy.cpu().numpy()
        track_ids = boxes.id.int().cpu().numpy()
        class_ids = boxes.cls.int().cpu().numpy()
        confidences = boxes.conf.cpu().numpy()

        # Process every tracked object
        for box, track_id, class_id, confidence in zip(
            coordinates, track_ids, class_ids, confidences
        ):

            x1, y1, x2, y2 = box

            # Calculate bounding-box center
            center_x = (x1 + x2) / 2
            center_y = (y1 + y2) / 2

            # Get object class name
            class_name = model.names[int(class_id)]

            # Store information
            trajectory_data.append({
                "frame": frame_number,
                "track_id": int(track_id),
                "class": class_name,
                "x1": float(x1),
                "y1": float(y1),
                "x2": float(x2),
                "y2": float(y2),
                "center_x": float(center_x),
                "center_y": float(center_y),
                "confidence": float(confidence)
            })

    frame_number += 1

    if frame_number % 100 == 0:
        print(f"Processed {frame_number} frames")

# 6. Release video
cap.release()

# 7. Convert collected data into DataFrame
df = pd.DataFrame(trajectory_data)

# 8. Save as CSV
output_path = "results/trajectories_buffer60_masked.csv"
df.to_csv(output_path, index=False)

print("\nTrajectory extraction completed!")
print("Total frames processed:", frame_number)
print("Total tracked observations:", len(df))
print("Unique tracked objects:", df["track_id"].nunique())
print("CSV saved at:", output_path)
