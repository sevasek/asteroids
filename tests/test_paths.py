import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

import paths


class TestResourcePath(unittest.TestCase):
    def setUp(self):
        self._had_meipass = hasattr(sys, "_MEIPASS")
        if self._had_meipass:
            self._meipass = sys._MEIPASS
            del sys._MEIPASS

    def tearDown(self):
        if hasattr(sys, "_MEIPASS"):
            del sys._MEIPASS
        if self._had_meipass:
            sys._MEIPASS = self._meipass

    def test_source_mode_resolves_relative_to_repo_root(self):
        expected_base = os.path.dirname(os.path.abspath(paths.__file__))
        self.assertEqual(
            paths.resource_path("music"),
            os.path.join(expected_base, "music"),
        )

    def test_frozen_mode_resolves_relative_to_meipass(self):
        sys._MEIPASS = "/fake/bundle/path"
        self.assertEqual(
            paths.resource_path("sfx/hyperdrive.mp3"),
            os.path.join("/fake/bundle/path", "sfx/hyperdrive.mp3"),
        )


class TestDataDir(unittest.TestCase):
    def setUp(self):
        self._had_frozen = hasattr(sys, "frozen")
        if self._had_frozen:
            self._frozen = sys.frozen
            del sys.frozen

    def tearDown(self):
        if hasattr(sys, "frozen"):
            del sys.frozen
        if self._had_frozen:
            sys.frozen = self._frozen

    def test_source_mode_uses_repo_root(self):
        expected = os.path.dirname(os.path.abspath(paths.__file__))
        self.assertEqual(paths.data_dir(), expected)

    def test_frozen_mode_uses_application_support_without_creating_it(self):
        sys.frozen = True
        with tempfile.TemporaryDirectory() as home:
            fake_target = os.path.join(
                home, "Library", "Application Support", "Asteroids"
            )
            with mock.patch("os.path.expanduser", return_value=fake_target):
                result = paths.data_dir()

            self.assertEqual(result, fake_target)
            self.assertFalse(os.path.isdir(fake_target))


class TestEnsureDir(unittest.TestCase):
    def test_creates_missing_directory_and_parents(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = os.path.join(tmp, "a", "b", "c")
            self.assertFalse(os.path.isdir(target))

            result = paths.ensure_dir(target)

            self.assertEqual(result, target)
            self.assertTrue(os.path.isdir(target))

    def test_existing_directory_is_a_noop(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = paths.ensure_dir(tmp)
            self.assertEqual(result, tmp)
            self.assertTrue(os.path.isdir(tmp))

    def test_empty_path_is_a_noop(self):
        self.assertEqual(paths.ensure_dir(""), "")


if __name__ == "__main__":
    unittest.main()
