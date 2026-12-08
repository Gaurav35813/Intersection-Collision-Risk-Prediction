
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("results/trajectories.csv")

# Select one sufficiently long track
track_id = df["track_id"].value_counts().idxmax()

vehicle = df[df["track_id"] == track_id].sort_values("frame")

print("Selected Track ID:", track_id)
print("Number of observations:", len(vehicle))
print(vehicle[["frame", "center_x", "center_y"]].head(10))

# Create three plots
fig, axes = plt.subplots(3, 1, figsize=(12, 12))

# X position against frame
axes[0].plot(vehicle["frame"], vehicle["center_x"], marker=".")
axes[0].set_title("X Position vs Frame")
axes[0].set_xlabel("Frame Number")
axes[0].set_ylabel("X Position (pixels)")
axes[0].grid(True)

# Y position against frame
axes[1].plot(vehicle["frame"], vehicle["center_y"], marker=".")
axes[1].set_title("Y Position vs Frame")
axes[1].set_xlabel("Frame Number")
axes[1].set_ylabel("Y Position (pixels)")
axes[1].grid(True)

# Spatial trajectory
axes[2].plot(vehicle["center_x"], vehicle["center_y"], marker=".")
axes[2].invert_yaxis()
axes[2].set_title("Spatial Trajectory")
axes[2].set_xlabel("X Position (pixels)")
axes[2].set_ylabel("Y Position (pixels)")
axes[2].grid(True)

plt.tight_layout()
plt.savefig("results/single_object_trajectory.png", dpi=300)
plt.show()
