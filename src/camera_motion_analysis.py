
import cv2
import pandas as pd
import numpy as np

VIDEO_PATH = "data/intersection_video.mp4"
OUTPUT_PATH = "results/camera_motion.csv"

cap = cv2.VideoCapture(VIDEO_PATH)

if not cap.isOpened():
    raise RuntimeError("Could not open video")

# ORB detects distinctive visual features
orb = cv2.ORB_create(nfeatures=2000)

# Feature matcher
matcher = cv2.BFMatcher(
    cv2.NORM_HAMMING,
    crossCheck=True
)

ret, previous_frame = cap.read()

if not ret:
    raise RuntimeError("Could not read first frame")

previous_gray = cv2.cvtColor(
    previous_frame, cv2.COLOR_BGR2GRAY
)

previous_keypoints, previous_descriptors = orb.detectAndCompute(
    previous_gray, None
)

frame_number = 1
motion_data = []

while True:

    ret, frame = cap.read()

    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    keypoints, descriptors = orb.detectAndCompute(
        gray, None
    )

    dx = dy = rotation = scale = np.nan
    matches_count = 0
    inliers_count = 0

    if (
        previous_descriptors is not None
        and descriptors is not None
    ):

        matches = matcher.match(
            previous_descriptors, descriptors
        )

        matches = sorted(
            matches, key=lambda x: x.distance
        )

        matches = matches[:500]
        matches_count = len(matches)

        if matches_count >= 10:

            points_previous = np.float32([
                previous_keypoints[m.queryIdx].pt
                for m in matches
            ])

            points_current = np.float32([
                keypoints[m.trainIdx].pt
                for m in matches
            ])

            # Estimate global camera transformation
            matrix, inliers = cv2.estimateAffinePartial2D(
                points_previous,
                points_current,
                method=cv2.RANSAC,
                ransacReprojThreshold=3.0
            )

            if matrix is not None:

                dx = matrix[0, 2]
                dy = matrix[1, 2]

                rotation = np.degrees(
                    np.arctan2(
                        matrix[1, 0],
                        matrix[0, 0]
                    )
                )

                scale = np.sqrt(
                    matrix[0, 0] ** 2 +
                    matrix[1, 0] ** 2
                )

                inliers_count = int(inliers.sum())

    motion_data.append({
        "frame": frame_number,
        "dx_pixels": dx,
        "dy_pixels": dy,
        "rotation_degrees": rotation,
        "scale": scale,
        "matches": matches_count,
        "inliers": inliers_count
    })

    previous_gray = gray
    previous_keypoints = keypoints
    previous_descriptors = descriptors

    frame_number += 1

    if frame_number % 100 == 0:
        print(f"Processed {frame_number} frames")

cap.release()

df = pd.DataFrame(motion_data)
df.to_csv(OUTPUT_PATH, index=False)

print("\nCamera motion analysis completed!")
print("Frames analyzed:", len(df))
print("Results saved:", OUTPUT_PATH)

print("\nAverage absolute translation:")
print("Horizontal:", df["dx_pixels"].abs().mean())
print("Vertical:", df["dy_pixels"].abs().mean())

print("\nAverage absolute rotation:")
print(df["rotation_degrees"].abs().mean())
