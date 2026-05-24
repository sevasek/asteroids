import math
import random
import pygame
import constants
from constants import STAR_COUNT, STAR_COLOR, STAR_MIN_SIZE, STAR_MAX_SIZE, STAR_TWINKLE_SPEED


class Star:
    def __init__(self):
        self.position = pygame.Vector2(
            random.uniform(0, constants.SCREEN_WIDTH),
            random.uniform(0, constants.SCREEN_HEIGHT)
        )
        self.size = random.randint(STAR_MIN_SIZE, STAR_MAX_SIZE)
        self.phase_offset = random.uniform(0, 2 * math.pi)


class StarField:
    def __init__(self):
        self.time_elapsed = 0
        self._star_surface = None
        self._generate_stars()
    
    def _generate_stars(self):
        base_area = 1280 * 720
        current_area = constants.SCREEN_WIDTH * constants.SCREEN_HEIGHT
        scaled_count = int(STAR_COUNT * (current_area / base_area))
        self.stars = [Star() for _ in range(scaled_count)]
    
    def resize(self):
        self._star_surface = None
        self._generate_stars()

    def _get_surface(self):
        if self._star_surface is None:
            self._star_surface = pygame.Surface((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT), pygame.SRCALPHA)
        return self._star_surface

    def update(self, dt):
        self.time_elapsed += dt

    def draw(self, screen):
        star_surface = self._get_surface()
        star_surface.fill((0, 0, 0, 0))

        for star in self.stars:
            brightness = (math.sin(self.time_elapsed * STAR_TWINKLE_SPEED + star.phase_offset) + 1) / 2
            alpha = int(80 + brightness * 175)
            color = (*STAR_COLOR, alpha)

            pygame.draw.circle(star_surface, color, (int(star.position.x), int(star.position.y)), star.size)

        screen.blit(star_surface, (0, 0))