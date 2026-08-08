"""Path helpers so bundled resources and save files resolve correctly both
when running from source and when frozen into a PyInstaller .app bundle."""
import os
import sys


def resource_path(relative_path: str) -> str:
    """Resolve a path to a read-only bundled asset (music/, sfx/)."""
    base = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, relative_path)


def data_dir() -> str:
    """Resolve a writable directory for save files (leaderboard, logs).

    When frozen, the app's working directory isn't reliably writable
    (e.g. launched from Finder), so data is stored under
    ~/Library/Application Support/Asteroids/. When running from source,
    the current directory is used to preserve existing behavior.
    """
    if getattr(sys, "frozen", False):
        path = os.path.expanduser("~/Library/Application Support/Asteroids")
        os.makedirs(path, exist_ok=True)
        return path
    return os.path.dirname(os.path.abspath(__file__))
