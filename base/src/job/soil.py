"""Soil-moisture alerts for FARM's fields: which fields are too dry, from the sensors' readings.

A sensor reports a field's moisture (percent of capacity) every hour or so. Each crop has a level
below which it needs water; a field whose latest reading in the run's window is below its crop's
level gets an alert. Windows are half-open: the start is included, the end isn't.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

# The level, in percent, below which each crop needs water.
THRESHOLDS: dict[str, float] = {"corn": 25.0, "soy": 22.0, "wheat": 18.0}
DEFAULT_THRESHOLD = 20.0


@dataclass(frozen=True)
class Reading:
    field_id: str
    crop: str
    taken_at: datetime
    moisture: float


@dataclass(frozen=True)
class Alert:
    field_id: str
    crop: str
    moisture: float
    threshold: float


def threshold(crop: str) -> float:
    return THRESHOLDS.get(crop, DEFAULT_THRESHOLD)


def in_window(readings: list[Reading], start: datetime, end: datetime) -> list[Reading]:
    """The readings taken in [start, end)."""
    return [r for r in readings if start <= r.taken_at < end]


def latest(readings: list[Reading]) -> dict[str, Reading]:
    """Each field's latest reading; of two taken at the same time, the later in the list."""
    out: dict[str, Reading] = {}
    for r in readings:
        if r.field_id not in out or r.taken_at >= out[r.field_id].taken_at:
            out[r.field_id] = r
    return out


def alerts(readings: list[Reading]) -> list[Alert]:
    """An alert for each field whose latest reading is below its crop's level, by field id."""
    out = []
    for field_id, r in sorted(latest(readings).items()):
        level = threshold(r.crop)
        if r.moisture < level:
            out.append(Alert(field_id, r.crop, r.moisture, level))
    return out
