import numpy as np
import cv2
from ultralytics import YOLO

# Load YOLO model
model = YOLO("yolo11n.pt")

# COCO road-user classes
road_user_classes = [0, 1, 2, 3, 5, 7, 16, 17, 18, 19]

# Input and output paths
video_path = "data/intersection_video.mp4"
output_path = "results/road_user_tracking_masked.mp4"

# Open video
cap = cv2.VideoCapture(video_path)

if not cap.isOpened():
    raise RuntimeError("Could not open input video")

fps = cap.get(cv2.CAP_PROP_FPS)
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

# Create output video
fourcc = cv2.VideoWriter_fourcc(*"mp4v")
writer = cv2.VideoWriter(output_path, fourcc, fps, (width, height))

if not writer.isOpened():
    raise RuntimeError("Could not create output video")

# Track road users using ByteTrack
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

    annotated_frame = results[0].plot()
    writer.write(annotated_frame)

cap.release()
writer.release()
cv2.destroyAllWindows()

print("Tracking completed!")
print(f"Output saved to: {output_path}")
