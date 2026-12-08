
import pandas as pd

# Video frame rate
FPS = 59

# Load trajectory data
df = pd.read_csv("results/trajectories.csv")

# Store statistics for every track
track_statistics = []

for track_id, group in df.groupby("track_id"):

    # Sort observations chronologically
    group = group.sort_values("frame")

    frames = group["frame"].to_numpy()

    # Number of observations
    observations = len(group)

    # First and last observed frames
    first_frame = frames[0]
    last_frame = frames[-1]

    # Difference between consecutive observed frames
    frame_differences = pd.Series(frames).diff().dropna()

    # Missing frames between observations
    missing_frames = int((frame_differences - 1).clip(lower=0).sum())

    # Largest consecutive gap
    max_gap = (
        int(max(frame_differences - 1))
        if len(frame_differences) > 0 else 0
    )

    # Frame span and duration
    frame_span = last_frame - first_frame + 1
    duration_seconds = (last_frame - first_frame) / FPS

    # Observation coverage within the track's frame span
    coverage = observations / frame_span

    track_statistics.append({
        "track_id": track_id,
        "class": group["class"].mode().iloc[0],
        "observations": observations,
        "first_frame": first_frame,
        "last_frame": last_frame,
        "duration_seconds": round(duration_seconds, 2),
        "missing_frames": missing_frames,
        "max_gap": max_gap,
        "coverage": round(coverage, 3)
    })

# Convert results into a DataFrame
stats = pd.DataFrame(track_statistics)

# Sort by number of observations
stats = stats.sort_values(
    by="observations",
    ascending=False
)

# Display summary
print("\n========== TRACKING SUMMARY ==========")

print("Total observations:", len(df))
print("Unique Track IDs:", df["track_id"].nunique())

print("\nTotal missing observations within track spans:",
      stats["missing_frames"].sum())

print("\nAverage track coverage:",
      round(stats["coverage"].mean(), 3))

print("\n========== TRACK STATISTICS ==========")

print(stats.to_string(index=False))

# Save statistics
stats.to_csv(
    "results/tracking_quality.csv",
    index=False
)

print("\nTracking analysis completed!")
print("Saved: results/tracking_quality.csv")
