
import pandas as pd

FILES = {
    "original": "results/trajectories.csv",
    "buffer60": "results/trajectories_buffer60.csv"
}

MIN_GAP = 5  # Ignore gaps shorter than 5 frames

for version, path in FILES.items():

    df = pd.read_csv(path)

    gap_events = []

    # Analyze each track separately
    for track_id, track in df.groupby("track_id"):

        track = track.sort_values("frame").reset_index(drop=True)

        for i in range(1, len(track)):

            previous = track.iloc[i - 1]
            current = track.iloc[i]

            missing_frames = (
                current["frame"] - previous["frame"] - 1
            )

            if missing_frames >= MIN_GAP:

                gap_events.append({
                    "track_id": track_id,
                    "class": previous["class"],
                    "last_seen_frame": int(previous["frame"]),
                    "next_seen_frame": int(current["frame"]),
                    "missing_frames": int(missing_frames),
                    "gap_seconds": round(missing_frames / 59, 3),
                    "previous_center_x": previous["center_x"],
                    "previous_center_y": previous["center_y"],
                    "next_center_x": current["center_x"],
                    "next_center_y": current["center_y"]
                })

    result = pd.DataFrame(gap_events)

    if not result.empty:
        result = result.sort_values(
            "missing_frames", ascending=False
        )

    output = f"results/gap_events_{version}.csv"
    result.to_csv(output, index=False)

    print(f"\n{version.upper()}")
    print("Total gaps of at least 5 frames:", len(result))
    print("CSV saved:", output)

    if not result.empty:
        print("\nLargest gaps:")
        print(result.head(10).to_string(index=False))
