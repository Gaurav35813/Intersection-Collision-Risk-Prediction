
import pandas as pd
import matplotlib.pyplot as plt

# Load tracking statistics
df = pd.read_csv("results/tracking_quality.csv")

# Create three subplots
fig, axes = plt.subplots(3, 1, figsize=(12, 14))

# ---------------------------------
# 1. Track duration distribution
# ---------------------------------

axes[0].hist(
    df["duration_seconds"],
    bins=20,
    edgecolor="black"
)

axes[0].set_title("Distribution of Track Durations")
axes[0].set_xlabel("Track Duration (seconds)")
axes[0].set_ylabel("Number of Tracks")
axes[0].grid(axis="y", alpha=0.3)


# ---------------------------------
# 2. Observations per Track ID
# ---------------------------------

axes[1].hist(
    df["observations"],
    bins=25,
    edgecolor="black"
)

axes[1].set_title("Observations per Track ID")
axes[1].set_xlabel("Number of Observations")
axes[1].set_ylabel("Number of Tracks")
axes[1].grid(axis="y", alpha=0.3)


# ---------------------------------
# 3. Maximum missing-frame gaps
# ---------------------------------

axes[2].hist(
    df["max_gap"],
    bins=20,
    edgecolor="black"
)

axes[2].set_title("Distribution of Maximum Frame Gaps")
axes[2].set_xlabel("Maximum Missing Frames")
axes[2].set_ylabel("Number of Tracks")
axes[2].grid(axis="y", alpha=0.3)


plt.tight_layout()

# Save visualization
plt.savefig(
    "results/tracking_quality_visualization.png",
    dpi=300
)

plt.show()

print("Tracking quality visualization completed!")
