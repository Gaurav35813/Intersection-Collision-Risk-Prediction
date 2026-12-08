
import cv2
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("results/camera_motion.csv")

# Accumulate frame-to-frame displacement
df["cumulative_x"] = df["dx_pixels"].cumsum()
df["cumulative_y"] = df["dy_pixels"].cumsum()

# Plot cumulative horizontal movement
plt.figure(figsize=(12, 5))
plt.plot(df["frame"], df["cumulative_x"])
plt.xlabel("Frame")
plt.ylabel("Cumulative horizontal displacement (pixels)")
plt.title("Cumulative horizontal camera movement")
plt.grid()
plt.savefig("results/cumulative_camera_x.png")
plt.show()

# Plot cumulative vertical movement
plt.figure(figsize=(12, 5))
plt.plot(df["frame"], df["cumulative_y"])
plt.xlabel("Frame")
plt.ylabel("Cumulative vertical displacement (pixels)")
plt.title("Cumulative vertical camera movement")
plt.grid()
plt.savefig("results/cumulative_camera_y.png")
plt.show()

print("Final cumulative horizontal displacement:",
      df["cumulative_x"].iloc[-1])

print("Final cumulative vertical displacement:",
      df["cumulative_y"].iloc[-1])
