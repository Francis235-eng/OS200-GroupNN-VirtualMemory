# Author: [Ashitey Andrew Armah] | Index: [225CS02000198] | Module 3: Belady's Anomaly & Faults vs Frames

from modules.module2_replacement import run_all_algorithms

def analyze_faults_vs_frames(
    reference_string: list[int], min_frames: int = 1, max_frames: int = 6
) -> dict:
    """Evaluates page replacement algorithms across a range of physical frame counts."""
    curve_data = []

    for frames in range(min_frames, max_frames + 1):
        results = run_all_algorithms(reference_string, frames)
        curve_data.append(
            {
                "Frames": frames,
                "FIFO": results["FIFO"]["faults"],
                "LRU": results["LRU"]["faults"],
                "Optimal": results["Optimal"]["faults"],
                "Clock": results["Clock"]["faults"],
            }
        )

    return {"curve_data": curve_data}