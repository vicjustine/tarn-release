"""Berth scheduling window arithmetic."""

from __future__ import annotations

from dataclasses import dataclass

SHIFT_MINUTES = 480


@dataclass(frozen=True)
class Window:
    berth: str
    start: int
    length: int

    @property
    def end(self) -> int:
        return self.start + self.length


def overlaps(a: Window, b: Window) -> bool:
    if a.berth != b.berth:
        return False
    return a.start <= b.end and b.start <= a.end


def shifts_needed(total_minutes: int) -> int:
    if total_minutes <= 0:
        return 0
    return -(-total_minutes // SHIFT_MINUTES)


def utilisation(windows: list[Window]) -> float:
    if not windows:
        return 0.0
    used = sum(w.length for w in windows)
    span = max(w.end for w in windows) - min(w.start for w in windows)
    return round(100 * used / span, 1) if span else 0.0
