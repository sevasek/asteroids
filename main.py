from __future__ import annotations

import random
import sys

import constants


def _check_pygame():
    try:
        import pygame.font
    except ImportError:
        print("ERROR: pygame.font module not available")
        print("On macOS: brew install sdl2_ttf && pip install pygame")
        sys.exit(1)


_check_pygame()

import pygame

from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import (
    AUDIO_SAMPLE_RATE,
    EXHAUST_COLORS,
    EXPLOSION_COUNT_LARGE_MAX,
    EXPLOSION_COUNT_LARGE_MIN,
    EXPLOSION_COUNT_MEDIUM_MAX,
    EXPLOSION_COUNT_MEDIUM_MIN,
    EXPLOSION_COUNT_SMALL_MAX,
    EXPLOSION_COUNT_SMALL_MIN,
    EXPLOSION_PARTICLE_LIFETIME_MAX,
    EXPLOSION_PARTICLE_LIFETIME_MIN,
    EXPLOSION_PARTICLE_SIZE_MAX,
    EXPLOSION_PARTICLE_SIZE_MIN,
    EXPLOSION_PARTICLE_SPEED_MAX,
    EXPLOSION_PARTICLE_SPEED_MIN,
    GAME_OVER_RETRY_TEXT_SIZE,
    GAME_OVER_SUBTEXT_SIZE,
    GAME_OVER_TEXT_SIZE,
    HUD_SCORE_SIZE,
    LEADERBOARD_ENTRY_SIZE,
    LEADERBOARD_MAX_NAME_LENGTH,
    LEADERBOARD_PROMPT_SIZE,
    LEADERBOARD_TITLE_SIZE,
    MAX_DELTA_TIME,
)
from hyperdrive import Hyperdrive
from leaderboard import Leaderboard
from logger import log_event, log_state, reset_logger
from menu import Menu, MenuElement
from music import init_music, start_music, stop_music
from paths import resource_path
from player import Player
from replay import draw_replay_stats
from shot import Shot
from starfield import StarField
from stats import compute_session_stats, extract_trajectory


def create_groups():
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (updatable, drawable, asteroids)
    AsteroidField.containers = (updatable,)
    Shot.containers = (updatable, drawable, shots)

    return updatable, drawable, asteroids, shots


def init_game():
    player = Player(constants.SCREEN_WIDTH / 2, constants.SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()
    return player, asteroid_field


def draw_game_over(screen, score, starfield, leaderboard=None):
    menu = Menu()

    if leaderboard:
        top_scores = leaderboard.get_top()
        if top_scores:
            menu.add_to_top(MenuElement("HIGH SCORES", font_size=LEADERBOARD_ENTRY_SIZE))
            for entry in top_scores:
                menu.add_to_middle(MenuElement(entry['name'], font_size=LEADERBOARD_ENTRY_SIZE, x_offset=-140))
                menu.add_to_middle(MenuElement(str(entry['score']), font_size=LEADERBOARD_ENTRY_SIZE, x_offset=120))
        else:
            menu.add_to_middle(MenuElement("Press ENTER to restart", font_size=GAME_OVER_RETRY_TEXT_SIZE))
            menu.add_to_bottom(MenuElement("Press ESC for menu", font_size=GAME_OVER_RETRY_TEXT_SIZE))
            menu.add_to_bottom(MenuElement("Press V for stats & replay", font_size=GAME_OVER_RETRY_TEXT_SIZE))
            menu.draw(screen, starfield)
            return
    else:
        menu.add_to_top(MenuElement("GAME OVER", font_size=GAME_OVER_TEXT_SIZE))
        menu.add_to_middle(MenuElement(f"Score: {score}", font_size=GAME_OVER_SUBTEXT_SIZE))

    menu.add_to_bottom(MenuElement("Press ENTER to restart", font_size=GAME_OVER_RETRY_TEXT_SIZE))
    menu.add_to_bottom(MenuElement("Press ESC for menu", font_size=GAME_OVER_RETRY_TEXT_SIZE))
    menu.add_to_bottom(MenuElement("Press V for stats & replay", font_size=GAME_OVER_RETRY_TEXT_SIZE))
    menu.draw(screen, starfield, middle_pairs=True if leaderboard else False)


def poll_events(menu_mode=False, starfield=None, allow_stats=False):
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            return "quit"
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                return "menu" if menu_mode else "quit"
            if event.key == pygame.K_RETURN:
                return "retry"
            if allow_stats and event.key == pygame.K_v:
                return "stats"
        if event.type == pygame.VIDEORESIZE:
            constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT = event.w, event.h
            if starfield:
                starfield.resize()
    return None


def show_stats_screen(screen, starfield, score, survival_time):
    stats = compute_session_stats(score, survival_time)
    trajectory = extract_trajectory()
    clock = pygame.time.Clock()

    while True:
        dt = clock.tick(60) / 1000
        starfield.update(dt)
        draw_replay_stats(screen, stats, trajectory, starfield)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"
            if event.type == pygame.KEYDOWN and event.key in (pygame.K_RETURN, pygame.K_ESCAPE):
                return None


def get_explosion_particle_count(radius):
    if radius >= 40:
        return random.randint(EXPLOSION_COUNT_LARGE_MIN, EXPLOSION_COUNT_LARGE_MAX)
    elif radius >= 20:
        return random.randint(EXPLOSION_COUNT_MEDIUM_MIN, EXPLOSION_COUNT_MEDIUM_MAX)
    else:
        return random.randint(EXPLOSION_COUNT_SMALL_MIN, EXPLOSION_COUNT_SMALL_MAX)


def spawn_explosion(position, radius, explosion_particles):
    from player import ExhaustParticle

    particle_count = get_explosion_particle_count(radius)

    for _ in range(particle_count):
        angle = random.uniform(0, 360)
        direction = pygame.Vector2(0, 1).rotate(angle)
        speed = random.uniform(EXPLOSION_PARTICLE_SPEED_MIN, EXPLOSION_PARTICLE_SPEED_MAX)
        velocity = direction * speed
        lifetime = random.uniform(EXPLOSION_PARTICLE_LIFETIME_MIN, EXPLOSION_PARTICLE_LIFETIME_MAX)
        size = random.randint(EXPLOSION_PARTICLE_SIZE_MIN, EXPLOSION_PARTICLE_SIZE_MAX)
        color = random.choice(EXHAUST_COLORS)
        particle = ExhaustParticle(position.copy(), velocity, lifetime, size, color)
        explosion_particles.append(particle)


def check_collisions(asteroids, shots, player, explosion_particles):
    player_hit = False
    score_delta = 0

    for a in list(asteroids):
        if player.collides_with(a):
            log_event("player_hit")
            player_hit = True
            break

        for s in shots.copy():
            if a.collides_with(s):
                log_event("asteroid_shot")
                spawn_explosion(a.position.copy(), a.radius, explosion_particles)
                a.split()
                s.kill()
                score_delta += 10
                break

    return player_hit, score_delta


_hud_font = None


def draw_score(screen, score):
    global _hud_font
    if _hud_font is None:
        _hud_font = pygame.font.Font(None, HUD_SCORE_SIZE)
    text = _hud_font.render(f"SCORE: {score}", True, "white")
    text_rect = text.get_rect(center=(constants.SCREEN_WIDTH // 2, 40))
    screen.blit(text, text_rect)


def draw(screen, drawable, starfield, explosion_particles, score):
    screen.fill("black")
    starfield.draw(screen)
    for particle in explosion_particles:
        if particle.is_alive():
            particle.draw(screen)
    for d in drawable:
        d.draw(screen)
    draw_score(screen, score)
    pygame.display.flip()


def run_game(screen, starfield, audio_enabled, run_hyperdrive=True):
    if run_hyperdrive:
        screen.fill("black")
        pygame.display.flip()
        clock = pygame.time.Clock()
        hyperdrive = Hyperdrive(starfield)

        if audio_enabled:
            try:
                hyperdrive_sound = pygame.mixer.Sound(resource_path("sfx/hyperdrive.mp3"))
                hyperdrive_sound.play()
            except Exception as e:
                print(f"Failed to play hyperdrive sound: {e}")

        while not hyperdrive.is_complete():
            dt = min(clock.tick(60) / 1000, MAX_DELTA_TIME)
            hyperdrive.update(dt)
            hyperdrive.draw(screen)
            pygame.display.flip()

    reset_logger()

    updatable, drawable, asteroids, shots = create_groups()
    explosion_particles = []
    player, asteroid_field = init_game()
    clock = pygame.time.Clock()
    score = 0
    survival_elapsed = 0
    total_time = 0.0
    _first_asteroid_spawned = False

    while True:
        dt = min(clock.tick(60) / 1000, MAX_DELTA_TIME)
        total_time += dt

        if poll_events(starfield=starfield) == "quit":
            return False, score, total_time

        starfield.update(dt)

        log_state(player, drawable, asteroids, shots)

        asteroid_field.score = score
        updatable.update(dt)

        explosion_particles = [p for p in explosion_particles if not p.update(dt)]

        if not _first_asteroid_spawned and len(asteroids) > 0:
            _first_asteroid_spawned = True
            if audio_enabled:
                start_music()

        player_hit, delta = check_collisions(asteroids, shots, player, explosion_particles)
        score += delta

        survival_elapsed += dt
        if survival_elapsed >= 1:
            score += 1
            survival_elapsed -= 1

        if player_hit:
            return True, score, total_time

        draw(screen, drawable, starfield, explosion_particles, score)


def draw_start_menu(screen, leaderboard, starfield):
    menu = Menu()
    menu.add_to_top(MenuElement("ASTEROIDS", font_size=LEADERBOARD_TITLE_SIZE))

    top_scores = leaderboard.get_top()
    if top_scores:
        menu.add_to_top(MenuElement("HIGH SCORES", font_size=LEADERBOARD_ENTRY_SIZE))
        for entry in top_scores:
            menu.add_to_middle(MenuElement(entry['name'], font_size=LEADERBOARD_ENTRY_SIZE, x_offset=-140))
            menu.add_to_middle(MenuElement(str(entry['score']), font_size=LEADERBOARD_ENTRY_SIZE, x_offset=120))
    else:
        menu.add_to_middle(MenuElement("No scores yet", font_size=LEADERBOARD_ENTRY_SIZE))

    menu.add_to_bottom(MenuElement("Press ENTER to start", font_size=LEADERBOARD_PROMPT_SIZE))
    menu.draw(screen, starfield, middle_pairs=True)


def draw_name_entry(screen, score, starfield, name=""):
    menu = Menu()
    menu.add_to_top(MenuElement("NEW HIGH SCORE!", font_size=GAME_OVER_TEXT_SIZE))
    menu.add_to_middle(MenuElement(f"Score: {score}", font_size=GAME_OVER_SUBTEXT_SIZE))
    menu.add_to_middle(MenuElement("Enter your name:", font_size=GAME_OVER_SUBTEXT_SIZE))
    menu.add_to_middle(MenuElement(name + "_", font_size=GAME_OVER_SUBTEXT_SIZE))
    menu.draw(screen, starfield)


def get_player_name(screen, score, starfield):
    name = ""
    drawing = True

    while drawing:
        draw_name_entry(screen, score, starfield, name)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return None
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return ""
                if event.key == pygame.K_RETURN:
                    drawing = False
                elif event.key == pygame.K_BACKSPACE:
                    name = name[:-1]
                elif len(name) < LEADERBOARD_MAX_NAME_LENGTH:
                    if event.unicode.isalnum():
                        name += event.unicode.upper()

    return name


def main():
    pygame.init()

    # Support fullscreen via command line argument
    fullscreen = "--fullscreen" in sys.argv or "-f" in sys.argv

    if fullscreen:
        desktop_size = pygame.display.get_desktop_sizes()[0]
        screen = pygame.display.set_mode(desktop_size, pygame.FULLSCREEN | pygame.SCALED)
    else:
        screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT), pygame.RESIZABLE)

    # CRITICAL: Update the constants module with actual screen size
    # This propagates to all other files that reference constants.SCREEN_WIDTH/HEIGHT
    constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT = screen.get_size()
    leaderboard = Leaderboard()
    starfield = StarField()
    clock = pygame.time.Clock()

    try:
        pygame.mixer.init(frequency=AUDIO_SAMPLE_RATE, size=-16, channels=2, buffer=512)
        audio_enabled = True
        init_music()
    except Exception as e:
        print(f"Audio initialization failed: {e}")
        audio_enabled = False

    try:
        while True:
            dt = clock.tick(60) / 1000
            starfield.update(dt)

            draw_start_menu(screen, leaderboard, starfield)

            waiting = True
            while waiting:
                event = poll_events(menu_mode=True, starfield=starfield)
                if event == "quit":
                    return
                if event == "retry":
                    waiting = False

            result, score, survival_time = run_game(screen, starfield, audio_enabled)
            if result is False:
                return

            show_leaderboard = False
            if leaderboard.is_high_score(score):
                name = get_player_name(screen, score, starfield)
                if name is None:
                    return
                if name:
                    leaderboard.add_score(name, score)
                    show_leaderboard = True

            go_to_start = False
            retry = False
            while not retry:
                dt = clock.tick(60) / 1000
                starfield.update(dt)

                draw_game_over(screen, score, starfield, leaderboard if show_leaderboard else None)

                event = poll_events(starfield=starfield, allow_stats=True)
                if event == "quit":
                    return
                if event == "menu":
                    retry = True
                    go_to_start = True
                if event == "retry":
                    retry = True
                    go_to_start = False
                if event == "stats":
                    if show_stats_screen(screen, starfield, score, survival_time) == "quit":
                        return

            if not go_to_start:
                result, score, survival_time = run_game(screen, starfield, audio_enabled)
                if result is False:
                    return

                show_leaderboard = False
                if leaderboard.is_high_score(score):
                    name = get_player_name(screen, score, starfield)
                    if name is None:
                        return
                    if name:
                        leaderboard.add_score(name, score)
                        show_leaderboard = True
    finally:
        if audio_enabled:
            stop_music()


if __name__ == "__main__":
    main()
