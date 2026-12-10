"""Minimal experiment tracker: one JSON line per run with params, metrics, data hash and code version."""
from __future__ import annotations

import hashlib
import json
import subprocess
import time
import uuid
from pathlib import Path


def file_sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def git_commit(repo: Path) -> str:
    try:
        return subprocess.check_output(["git", "-C", str(repo), "rev-parse", "--short", "HEAD"],
                                       stderr=subprocess.DEVNULL, text=True).strip()
    except Exception:
        return "unknown"


def log_run(log_path: Path, name: str, params: dict, metrics: dict, data_path: Path, repo: Path, tags: dict | None = None) -> dict:
    record = {
        "run_id": uuid.uuid4().hex[:8],
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "name": name,
        "params": {k: (v if isinstance(v, (int, float, str, bool, type(None))) else str(v)) for k, v in params.items()},
        "metrics": {k: round(float(v), 5) for k, v in metrics.items()},
        "data_sha256": file_sha256(data_path)[:16],
        "git_commit": git_commit(repo),
        "tags": tags or {},
    }
    log_path.parent.mkdir(parents=True, exist_ok=True)
    with open(log_path, "a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")
    return record
