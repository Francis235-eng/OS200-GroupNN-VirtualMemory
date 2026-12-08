# Author: Elisha Sedudzi Norvor | Index: 225CS0200017 | Shared Utility: JSON Loader

import json
from pathlib import Path

def load_workload(file_path: str | Path) -> dict:
    """Loads and validates a virtual memory workload JSON file."""
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"Workload file not found: {path}")

    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    return data