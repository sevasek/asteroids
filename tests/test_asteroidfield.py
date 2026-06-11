import unittest
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

try:
    import pygame
    pygame.init()
    from asteroidfield import AsteroidField
    import constants
except ImportError:
    pygame = None


@unittest.skipIf(pygame is None, "pygame not installed")
class TestDifficultyProgression(unittest.TestCase):
    def setUp(self):
        updatable = pygame.sprite.Group()
        drawable = pygame.sprite.Group()
        asteroids = pygame.sprite.Group()
        AsteroidField.containers = (updatable,)
        self.field = AsteroidField()

    def test_spawn_rate_at_zero_score(self):
        self.field.score = 0
        rate = self.field._get_spawn_rate()
        self.assertAlmostEqual(rate, constants.ASTEROID_SPAWN_RATE_SECONDS, places=3)

    def test_spawn_rate_decreases_with_score(self):
        self.field.score = 0
        rate_at_0 = self.field._get_spawn_rate()
        self.field.score = constants.DIFFICULTY_SCORE_STEP
        rate_at_step = self.field._get_spawn_rate()
        self.assertLess(rate_at_step, rate_at_0)

    def test_spawn_rate_halves_at_score_step(self):
        self.field.score = 0
        rate_at_0 = self.field._get_spawn_rate()
        self.field.score = constants.DIFFICULTY_SCORE_STEP
        rate_at_step = self.field._get_spawn_rate()
        self.assertAlmostEqual(rate_at_step, rate_at_0 / 2.0, places=3)

    def test_spawn_rate_never_below_minimum(self):
        self.field.score = 10_000
        rate = self.field._get_spawn_rate()
        self.assertGreaterEqual(rate, constants.DIFFICULTY_MIN_SPAWN_RATE)


if __name__ == "__main__":
    unittest.main()
