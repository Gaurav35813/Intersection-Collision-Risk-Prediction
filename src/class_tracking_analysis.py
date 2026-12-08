
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("results/tracking_quality.csv")

# Summary by object class
summary = df.groupby("class").agg(
    total_tracks=("track_id", "count"),
    mean_duration=("duration_seconds", "mean"),
    median_duration=("duration_seconds", "median"),
    mean_observations=("observations", "mean"),
    median_observations=("observations", "median"),
    mean_coverage=("coverage", "mean")
).round(2)

print("\n===== TRACKING ANALYSIS BY CLASS =====")
print(summary.to_string())

# Plot track duration by class
plt.figure(figsize=(12, 7))

classes = df["class"].unique()

duration_data = [
    df[df["class"] == cls]["duration_seconds"]
    for cls in classes
]

plt.boxplot(duration_data, tick_labels=classes)

plt.xlabel("Object Class")
plt.ylabel("Track Duration (seconds)")
plt.title("Track Duration Distribution by Object Class")
plt.grid(axis="y", alpha=0.3)

plt.tight_layout()
plt.savefig(
    "results/class_track_duration.png",
    dpi=300
)

plt.show()

# Save summary
summary.to_csv("results/class_tracking_summary.csv")

print("\nAnalysis completed!")
