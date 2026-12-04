
import cv2
import os

# Input video
video_path = "data/intersection_video.mp4"

# Output directory
output_dir = "results/frames"
os.makedirs(output_dir, exist_ok=True)

# Open video
cap = cv2.VideoCapture(video_path)

if not cap.isOpened():
    raise RuntimeError("Could not open video")

fps = cap.get(cv2.CAP_PROP_FPS)

# Extract one frame every second
frame_interval = int(round(fps))

frame_count = 0
saved_count = 0

while True:

    ret, frame = cap.read()

    if not ret:
        break

    # Save one frame per second
    if frame_count % frame_interval == 0:

        filename = f"frame_{saved_count:03d}.jpg"
        filepath = os.path.join(output_dir, filename)

        cv2.imwrite(filepath, frame)

        saved_count += 1

    frame_count += 1

cap.release()

print("Frame extraction completed!")
print("Total frames processed:", frame_count)
print("Frames saved:", saved_count)
print("Output directory:", output_dir)
