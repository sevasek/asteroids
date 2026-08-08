import json
import os

from paths import data_dir

EVENTS_PATH = os.path.join(data_dir(), "game_events.jsonl")
STATE_PATH = os.path.join(data_dir(), "game_state.jsonl")


def _read_jsonl(path):
    if not os.path.exists(path):
        return []
    entries = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                entries.append(json.loads(line))
            except json.JSONDecodeError:
                continue
    return entries


def compute_session_stats(score, survival_time, events_path=EVENTS_PATH):
    events = _read_jsonl(events_path)
    shots_fired = sum(1 for e in events if e.get("type") == "shot_fired")
    asteroids_destroyed = sum(1 for e in events if e.get("type") == "asteroid_shot")
    accuracy = (asteroids_destroyed / shots_fired * 100) if shots_fired else 0.0

    return {
        "score": score,
        "shots_fired": shots_fired,
        "asteroids_destroyed": asteroids_destroyed,
        "accuracy": accuracy,
        "survival_time": survival_time,
    }


def extract_trajectory(state_path=STATE_PATH):
    states = _read_jsonl(state_path)
    points = []
    for entry in states:
        player = entry.get("player")
        if player and "pos" in player:
            points.append(tuple(player["pos"]))
    return points
