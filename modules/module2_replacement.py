# Author: OWOO FRANCIS NANA KWABLLLA| Index: 225CS02000311 | Module 2: Page Replacement (FIFO, LRU, Optimal, Clock)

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


def simulate_fifo(reference_string: list[int], num_frames: int) -> dict:
    frames: list[int] = []
    pointer = 0
    steps = []
    faults = 0
    hits = 0

    for step_idx, page in enumerate(reference_string, start=1):
        if page in frames:
            hits += 1
            status = "Hit"
        else:
            faults += 1
            status = "Fault"
            if len(frames) < num_frames:
                frames.append(page)
            else:
                frames[pointer] = page
                pointer = (pointer + 1) % num_frames

        steps.append(
            {
                "step": step_idx,
                "page": page,
                "frames": _pad_frames(frames.copy(), num_frames),
                "status": status,
            }
        )

    return _format_result("FIFO", steps, faults, hits)


def simulate_lru(reference_string: list[int], num_frames: int) -> dict:
    frames: list[int] = []
    last_used: dict[int, int] = {}
    steps = []
    faults = 0
    hits = 0

    for step_idx, page in enumerate(reference_string, start=1):
        if page in frames:
            hits += 1
            status = "Hit"
        else:
            faults += 1
            status = "Fault"
            if len(frames) < num_frames:
                frames.append(page)
            else:
                lru_page = min(frames, key=lambda p: last_used[p])
                replace_idx = frames.index(lru_page)
                frames[replace_idx] = page

        last_used[page] = step_idx
        steps.append(
            {
                "step": step_idx,
                "page": page,
                "frames": _pad_frames(frames.copy(), num_frames),
                "status": status,
            }
        )

    return _format_result("LRU", steps, faults, hits)
