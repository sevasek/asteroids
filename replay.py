import pygame
import constants
from constants import (
    GAME_OVER_TEXT_SIZE,
    GAME_OVER_SUBTEXT_SIZE,
    GAME_OVER_RETRY_TEXT_SIZE,
    REPLAY_BOX_MARGIN,
    REPLAY_LINE_COLOR,
    REPLAY_START_COLOR,
    REPLAY_END_COLOR,
)

_font_cache = {}


def _get_font(size):
    if size not in _font_cache:
        _font_cache[size] = pygame.font.SysFont(None, size)
    return _font_cache[size]


def _draw_text(screen, text, size, center, color="white"):
    surface = _get_font(size).render(text, True, color)
    screen.blit(surface, surface.get_rect(center=center))


def _draw_trajectory(screen, trajectory, box_rect):
    pygame.draw.rect(screen, (80, 80, 80), box_rect, 1)

    if len(trajectory) < 2:
        _draw_text(screen, "No replay data", GAME_OVER_RETRY_TEXT_SIZE, box_rect.center)
        return

    scale_x = box_rect.width / constants.SCREEN_WIDTH
    scale_y = box_rect.height / constants.SCREEN_HEIGHT

    points = [
        (box_rect.left + x * scale_x, box_rect.top + y * scale_y)
        for x, y in trajectory
    ]

    pygame.draw.lines(screen, REPLAY_LINE_COLOR, False, points, 2)
    pygame.draw.circle(screen, REPLAY_START_COLOR, points[0], 5)
    pygame.draw.circle(screen, REPLAY_END_COLOR, points[-1], 5)


def draw_replay_stats(screen, stats, trajectory, starfield=None):
    screen.fill("black")
    if starfield:
        starfield.draw(screen)

    center_x = constants.SCREEN_WIDTH // 2

    _draw_text(screen, "SESSION STATS & REPLAY", GAME_OVER_TEXT_SIZE, (center_x, 70))

    minutes, seconds = divmod(int(stats["survival_time"]), 60)
    lines = [
        f"Score: {stats['score']}",
        f"Shots Fired: {stats['shots_fired']}",
        f"Asteroids Destroyed: {stats['asteroids_destroyed']}",
        f"Accuracy: {stats['accuracy']:.0f}%",
        f"Survival Time: {minutes:02d}:{seconds:02d}",
    ]

    stats_x = center_x // 2
    y = 170
    for line in lines:
        _draw_text(screen, line, GAME_OVER_SUBTEXT_SIZE, (stats_x, y))
        y += 40

    box_size = min(center_x - REPLAY_BOX_MARGIN, constants.SCREEN_HEIGHT - 260)
    box_rect = pygame.Rect(0, 0, box_size, box_size)
    box_rect.center = (center_x + center_x // 2, constants.SCREEN_HEIGHT // 2 + 20)

    _draw_text(screen, "Flight Path (first 16s)", GAME_OVER_RETRY_TEXT_SIZE, (box_rect.centerx, box_rect.top - 20))
    _draw_trajectory(screen, trajectory, box_rect)

    _draw_text(screen, "Press ENTER or ESC to go back", GAME_OVER_RETRY_TEXT_SIZE, (center_x, constants.SCREEN_HEIGHT - 40))

    pygame.display.flip()
