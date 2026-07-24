import json
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from stats import compute_session_stats, extract_trajectory


class TestStats(unittest.TestCase):
    def setUp(self):
        self.events_file = "test_game_events.jsonl"
        self.state_file = "test_game_state.jsonl"

    def tearDown(self):
        for path in (self.events_file, self.state_file):
            if os.path.exists(path):
                os.remove(path)

    def _write_jsonl(self, path, entries):
        with open(path, "w") as f:
            for entry in entries:
                f.write(json.dumps(entry) + "\n")

    def test_compute_session_stats_counts_shots_and_hits(self):
        self._write_jsonl(self.events_file, [
            {"type": "shot_fired"},
            {"type": "shot_fired"},
            {"type": "asteroid_shot"},
            {"type": "shot_fired"},
            {"type": "asteroid_split"},
        ])
        result = compute_session_stats(150, 42.5, events_path=self.events_file)
        self.assertEqual(result["score"], 150)
        self.assertEqual(result["shots_fired"], 3)
        self.assertEqual(result["asteroids_destroyed"], 1)
        self.assertAlmostEqual(result["accuracy"], 100 / 3)
        self.assertEqual(result["survival_time"], 42.5)

    def test_compute_session_stats_no_shots_fired(self):
        result = compute_session_stats(0, 5.0, events_path=self.events_file)
        self.assertEqual(result["shots_fired"], 0)
        self.assertEqual(result["accuracy"], 0.0)

    def test_extract_trajectory_reads_player_positions(self):
        self._write_jsonl(self.state_file, [
            {"player": {"pos": [10.0, 20.0]}},
            {"player": {"pos": [15.5, 25.5]}},
        ])
        points = extract_trajectory(state_path=self.state_file)
        self.assertEqual(points, [(10.0, 20.0), (15.5, 25.5)])

    def test_extract_trajectory_missing_file(self):
        self.assertEqual(extract_trajectory(state_path="does_not_exist.jsonl"), [])


if __name__ == "__main__":
    unittest.main()
