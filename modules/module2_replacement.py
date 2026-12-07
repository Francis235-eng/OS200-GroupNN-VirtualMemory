
def _format_result(algorithm: str, steps: list[dict], faults: int, hits: int) -> dict:
    total = faults + hits
    fault_rate = (faults / total * 100) if total > 0 else 0.0
    hit_rate = (hits / total * 100) if total > 0 else 0.0
    return {
        "algorithm": algorithm,
        "steps": steps,
        "faults": faults,
        "hits": hits,
        "fault_rate": round(fault_rate, 2),
        "hit_rate": round(hit_rate, 2),
    }

def _pad_frames(frames: list[int], num_frames: int) -> list:
    return frames + [None] * (num_frames - len(frames))
