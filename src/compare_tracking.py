
import pandas as pd

files = {
    "Original": "results/trajectories.csv",
    "Buffer 60": "results/trajectories_buffer60.csv"
}

for name, path in files.items():

    df = pd.read_csv(path)

    track_summary = df.groupby("track_id").agg(
        observations=("frame", "count"),
        first_frame=("frame", "min"),
        last_frame=("frame", "max")
    )

    track_summary["duration_sec"] = (
        track_summary["last_frame"] -
        track_summary["first_frame"]
    ) / 59

    track_summary["coverage"] = (
        track_summary["observations"] /
        (
            track_summary["last_frame"] -
            track_summary["first_frame"] + 1
        )
    )

    print(f"\n{'=' * 40}")
    print(name)
    print(f"{'=' * 40}")

    print("Total observations:", len(df))
    print("Unique track IDs:", df["track_id"].nunique())
    print("Median duration:", round(
        track_summary["duration_sec"].median(), 2
    ), "seconds")
    print("Mean duration:", round(
        track_summary["duration_sec"].mean(), 2
    ), "seconds")
    print("Median coverage:", round(
        track_summary["coverage"].median() * 100, 2
    ), "%")

    print("Tracks with at least one gap:",
          (track_summary["observations"] <
           track_summary["last_frame"] -
           track_summary["first_frame"] + 1).sum())
