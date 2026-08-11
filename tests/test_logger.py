import json
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

import logger
from constants import LOG_FPS


def _read_jsonl(path):
    with open(path) as f:
        return [json.loads(line) for line in f if line.strip()]


class TestLogEvent(unittest.TestCase):
    def setUp(self):
        logger.reset_logger()
        self.events_file = "test_game_events.jsonl"

    def tearDown(self):
        logger.reset_logger()
        if os.path.exists(self.events_file):
            os.remove(self.events_file)

    def test_log_event_writes_type_and_details_to_injected_path(self):
        logger.log_event("asteroid_shot", events_path=self.events_file, size=2)

        entries = _read_jsonl(self.events_file)
        self.assertEqual(len(entries), 1)
        self.assertEqual(entries[0]["type"], "asteroid_shot")
        self.assertEqual(entries[0]["size"], 2)

    def test_log_event_appends_on_subsequent_calls(self):
        logger.log_event("shot_fired", events_path=self.events_file)
        logger.log_event("player_hit", events_path=self.events_file)

        entries = _read_jsonl(self.events_file)
        self.assertEqual([e["type"] for e in entries], ["shot_fired", "player_hit"])

class TestLogState(unittest.TestCase):
    def setUp(self):
        logger.reset_logger()
        self.state_file = "test_game_state.jsonl"

    def tearDown(self):
        logger.reset_logger()
        if os.path.exists(self.state_file):
            os.remove(self.state_file)

    def test_log_state_throttles_until_log_fps_frames_elapsed(self):
        for _ in range(LOG_FPS - 1):
            logger.log_state(None, [], [], [], state_path=self.state_file)
        self.assertFalse(os.path.exists(self.state_file))

        logger.log_state(None, [], [], [], state_path=self.state_file)
        entries = _read_jsonl(self.state_file)
        self.assertEqual(len(entries), 1)
        self.assertEqual(entries[0]["frame"], LOG_FPS)

    def test_reset_logger_restarts_frame_count(self):
        for _ in range(LOG_FPS):
            logger.log_state(None, [], [], [], state_path=self.state_file)
        logger.reset_logger()
        os.remove(self.state_file)

        for _ in range(LOG_FPS - 1):
            logger.log_state(None, [], [], [], state_path=self.state_file)
        self.assertFalse(os.path.exists(self.state_file))


if __name__ == "__main__":
    unittest.main()
