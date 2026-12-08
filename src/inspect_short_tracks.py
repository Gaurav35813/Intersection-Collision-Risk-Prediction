
import pandas as pd

# Load tracking statistics
df = pd.read_csv("results/tracking_quality.csv")

print("\n===== TRACK DURATION ANALYSIS =====")

thresholds = [1, 5, 10, 30, 59, 118, 295]

for threshold in thresholds:

    count = (df["observations"] < threshold).sum()

    percentage = count / len(df) * 100

    print(
        f"Tracks with fewer than {threshold} observations: "
        f"{count} ({percentage:.2f}%)"
    )

# Inspect the shortest tracks
short_tracks = df.sort_values(
    by="observations",
    ascending=True
)

print("\n===== 20 SHORTEST TRACKS =====")

print(
    short_tracks[
        [
            "track_id",
            "class",
            "observations",
            "first_frame",
            "last_frame",
            "duration_seconds",
            "missing_frames",
            "max_gap",
            "coverage"
        ]
    ].head(20).to_string(index=False)
)

# Save short-track analysis
short_tracks.head(20).to_csv(
    "results/short_tracks.csv",
    index=False
)

print("\nSaved: results/short_tracks.csv")
