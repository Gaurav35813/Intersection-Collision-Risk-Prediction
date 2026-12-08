
import cv2
import pandas as pd
from ultralytics import YOLO

VIDEO_PATH = "data/intersection_video.mp4"
MODEL_PATH = "yolo11n.pt"
OUTPUT_PATH = "results/track184_detection_check.csv"

model = YOLO(MODEL_PATH)
cap = cv2.VideoCapture(VIDEO_PATH)

records = []

# Inspect the frames around Track ID 184's gaps
frames_to_check = set(range(52, 113))

frame_number = 0

while True:
    success, frame = cap.read()

    if not success:
        break

    if frame_number in frames_to_check:
        results = model.predict(
            frame,
            classes=[0],       # Person only
            imgsz=1280,
            conf=0.20,
            verbose=False
        )

        for result in results:
            for box in result.boxes:
                x1, y1, x2, y2 = box.xyxy[0].cpu().tolist()

                records.append({
                    "frame": frame_number,
                    "center_x": (x1 + x2) / 2,
                    "center_y": (y1 + y2) / 2,
                    "x1": x1,
                    "y1": y1,
                    "x2": x2,
                    "y2": y2,
                    "confidence": float(box.conf[0])
                })

    frame_number += 1

cap.release()

df = pd.DataFrame(records)
df.to_csv(OUTPUT_PATH, index=False)

print(f"Detection-only analysis saved: {OUTPUT_PATH}")
print(f"Total person detections: {len(df)}")
print(df.groupby("frame").size().to_string())
