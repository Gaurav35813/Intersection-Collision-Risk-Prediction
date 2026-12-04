
import cv2

# Step 1: Define video path
video_path = "data/intersection_video.mp4"

# Step 2: Open video
cap = cv2.VideoCapture(video_path)

# Step 3: Check whether video opened
if not cap.isOpened():
    print("Error: Could not open video")
    exit()

# Step 4: Extract video properties
fps = cap.get(cv2.CAP_PROP_FPS)
total_frames = cap.get(cv2.CAP_PROP_FRAME_COUNT)

width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

duration = total_frames / fps

# Step 5: Display information
print("VIDEO INFORMATION")
print("-----------------")
print("FPS:", fps)
print("Total frames:", int(total_frames))
print("Resolution:", width, "x", height)
print("Duration:", round(duration, 2), "seconds")

# Step 6: Read and display frames
while True:

    ret, frame = cap.read()

    if not ret:
        break

    cv2.imshow("Intersection Traffic Video", frame)

    # Press q to close the video
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# Step 7: Release resources
cap.release()
cv2.destroyAllWindows()
