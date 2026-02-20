"""File I/O utilities for saving structured outputs."""

from __future__ import annotations

import csv
import json
import logging
from datetime import datetime
from pathlib import Path
from typing import Any

logger = logging.getLogger(__name__)


def _timestamped_name(prefix: str, ext: str) -> str:
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    return f"{prefix}_{ts}.{ext}"


def save_json(data: Any, output_dir: Path, prefix: str) -> Path:
    """Save data as a pretty-printed JSON file and return the path."""
    output_dir.mkdir(parents=True, exist_ok=True)
    path = output_dir / _timestamped_name(prefix, "json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False, default=str)
    logger.info("Saved JSON: %s", path)
    return path


def save_csv(rows: list[dict], output_dir: Path, prefix: str) -> Path:
    """Save a list of dicts as a CSV file and return the path."""
    output_dir.mkdir(parents=True, exist_ok=True)
    path = output_dir / _timestamped_name(prefix, "csv")
    if not rows:
        path.write_text("")
        return path
    fieldnames = list(rows[0].keys())
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    logger.info("Saved CSV: %s", path)
    return path


def save_text(text: str, output_dir: Path, prefix: str) -> Path:
    """Save plain text and return the path."""
    output_dir.mkdir(parents=True, exist_ok=True)
    path = output_dir / _timestamped_name(prefix, "txt")
    path.write_text(text, encoding="utf-8")
    logger.info("Saved text: %s", path)
    return path


def load_json(path: Path) -> Any:
    """Load and return parsed JSON from a file."""
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)
