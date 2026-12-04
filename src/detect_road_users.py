
import cv2
import os
from ultralytics import YOLO

# Input and output paths
video_path = "data/intersection_video.mp4"
output_path = "results/road_user_detection_baseline.mp4"

os.makedirs("results", exist_ok=True)

# Load pretrained YOLO model
model = YOLO("yolo11n.pt")

# COCO classes:
# 0  = Person
# 1  = Bicycle
# 2  = Car
# 3  = Motorcycle
# 5  = Bus
# 7  = Truck
# 16 = Dog
# 17 = Horse
# 18 = Sheep
# 19 = Cow

road_user_classes = [0, 1, 2, 3, 5, 7, 16, 17, 18, 19]

# Open video
cap = cv2.VideoCapture(video_path)

if not cap.isOpened():
    raise RuntimeError("Could not open video")

fps = cap.get(cv2.CAP_PROP_FPS)
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

# Output video writer
fourcc = cv2.VideoWriter_fourcc(*"mp4v")

writer = cv2.VideoWriter(
    output_path,
    fourcc,
    fps,
    (width, height)
)

frame_count = 0

while True:

    ret, frame = cap.read()

    if not ret:
        break

    results = model.predict(
        frame,
        classes=road_user_classes,
        imgsz=1280,
        conf=0.20,
        iou=0.50,
        max_det=300,
        verbose=False
    )

    annotated_frame = results[0].plot()

    writer.write(annotated_frame)

    frame_count += 1

    if frame_count % 50 == 0:
        print("Processed frames:", frame_count)

cap.release()
writer.release()

print("Road-user detection completed!")
print("Total frames processed:", frame_count)
print("Output:", output_path)
