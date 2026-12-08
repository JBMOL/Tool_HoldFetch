"""hold_fetch_tool.paths

Path helpers (cross-machine defaults).
"""
from __future__ import annotations

import os


def get_desktop_dir() -> str:
    """Best-effort Desktop path on Windows/macOS/Linux.

    Notes:
    - Many Windows setups redirect Desktop to OneDrive.
    - Spanish Windows may use 'Escritorio' on OneDrive.
    """
    home = os.path.expanduser("~")

    candidates = [
        os.path.join(home, "Desktop"),
        os.path.join(home, "OneDrive", "Desktop"),
        os.path.join(home, "OneDrive", "Escritorio"),
        os.path.join(home, "OneDrive - Personal", "Desktop"),
    ]

    for p in candidates:
        if os.path.isdir(p):
            return p

    # Fallback: even if it doesn't exist, we still return a sensible path
    return os.path.join(home, "Desktop")


def default_holdfetch_dir() -> str:
    """Default folder: Desktop/TEMP/HoldFetch"""
    return os.path.join(get_desktop_dir(), "TEMP", "HoldFetch")


def ensure_dir(path: str) -> str:
    """Create the directory if missing; returns the same path."""
    if path and not os.path.isdir(path):
        os.makedirs(path, exist_ok=True)
    return path
