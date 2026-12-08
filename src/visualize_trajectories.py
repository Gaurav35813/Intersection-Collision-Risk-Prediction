
import pandas as pd
import matplotlib.pyplot as plt
import os

# 1. Load trajectory data
df = pd.read_csv("results/trajectories.csv")

# 2. Display basic information
print("Total observations:", len(df))
print("Unique tracked objects:", df["track_id"].nunique())

# 3. Create trajectory plot
plt.figure(figsize=(12, 9))

# 4. Plot each tracked object
for track_id, group in df.groupby("track_id"):

    # Sort positions according to frame number
    group = group.sort_values("frame")

    # Ignore very short tracks
    if len(group) < 5:
        continue

    plt.plot(
        group["center_x"],
        group["center_y"],
        marker=".",
        markersize=3,
        linewidth=1,
        label=f"ID {track_id}"
    )

# 5. Image coordinates start at the top-left
plt.gca().invert_yaxis()

plt.xlabel("X coordinate (pixels)")
plt.ylabel("Y coordinate (pixels)")
plt.title("Road User Trajectories")

plt.grid(True)
plt.tight_layout()

# 6. Save plot
os.makedirs("results", exist_ok=True)

plt.savefig(
    "results/trajectory_plot.png",
    dpi=300
)

plt.show()

print("Trajectory plot saved successfully!")
