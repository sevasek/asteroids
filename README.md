# Asteroids

A feature-rich Asteroids arcade game clone built with Pygame and Python 3.13+, featuring procedural music, particle effects, and dynamic difficulty progression.

## Table of Contents
- [Description](#description)
- [Features](#features)
- [Installation](#installation)
- [Building a Standalone macOS App](#building-a-standalone-macos-app)
- [How to Play](#how-to-play)
- [Game Rules](#game-rules)
- [Project Structure](#project-structure)
- [Configuration](#configuration)
- [Logging](#logging)
- [🚀 Roadmap & Future Releases](#-roadmap--future-releases)

## Description
A fully functional clone of the classic 1979 Asteroids arcade game, extended well beyond the original with procedural music, hit-combo audio, explosion particles, an animated hyperdrive intro, a persistent high-score leaderboard, and adaptive difficulty.

## Features
- Authentic Asteroids gameplay with Pygame rendering
- Player ship with rotation and thrust controls
- Projectile shooting with cooldown mechanics
- Destructible asteroids that split into smaller pieces on impact
- Screen wrapping for all game objects
- Score tracking for destroyed asteroids
- Game over screen with retry functionality
- JSONL-based game state and event logging
- **Hyperdrive intro**: Star Wars-style warp tunnel animation before each game (3 seconds)
- **Twinkling starfield**: Dynamic background with 100 animated stars
- **High score leaderboard**: Persistent top 10 scores with player names (up to 12 characters)
- **Dynamic menu system**: Auto-layout menus that work with any resolution
- **Exhaust particle system**: Blue ion particle trail with emission rate scaled to thrust intensity
- **Explosion particle effects**: Size-scaled particle bursts on asteroid destruction (5–30 particles depending on asteroid class)
- **Musical hit-combo SFX**: Ascending A-minor pentatonic notes on consecutive asteroid kills, resetting after a 0.5 s gap
- **Procedural background music**: A-minor bass/chord sequencer at 120 BPM with dynamic intensity tied to score
- **Adaptive difficulty**: Spawn interval halves every 100 points (floor: 0.20 s) — the game never lets up

## Installation

### Prerequisites
- Python 3.13 or higher
- [uv](https://github.com/astral-sh/uv) (recommended package manager) or pip

### Steps
1. Clone the repository:
   ```bash
   git clone https://github.com/sevasek/asteroids.git
   cd asteroids
   ```

2. Install dependencies using uv (recommended):
   ```bash
   uv sync
   ```
   Or using pip:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   pip install -e .
   ```

### Troubleshooting

**macOS: `ModuleNotFoundError: pygame.font`**
If you get an error about `pygame.font` not being available, install SDL2_ttf before pygame:
```bash
brew install sdl2_ttf
pip install pygame
```

### Running the Game
```bash
# With uv
uv run python main.py

# With pip (activate venv first)
python main.py

# Fullscreen mode (either flag works)
uv run python main.py --fullscreen
uv run python main.py -f
```

## Building a Standalone macOS App

Package the game as a self-contained `.app` bundle (no Python or dependencies required to run it) using [PyInstaller](https://pyinstaller.org/):

```bash
./build_app.sh
```

This produces `dist/Asteroids.app`, which bundles the interpreter, pygame/numpy, and the `music/`/`sfx/` assets. Launch it like any macOS app:
```bash
open dist/Asteroids.app
```

Save data (leaderboard and session logs) is written to `~/Library/Application Support/Asteroids/` when running the bundled app, since the app's working directory isn't reliably writable when launched from Finder. When running from source (`python main.py`), save data stays in the project directory as before.

`build/` and `dist/` are gitignored — rerun `./build_app.sh` any time to produce a fresh build.

## How to Play

### Controls
| Key | Action |
|-----|--------|
| `A` | Rotate ship left |
| `D` | Rotate ship right |
| `W` | Thrust forward (fires blue ion exhaust trail) |
| `S` | Thrust backward |
| `SPACE` | Shoot projectiles (0.3 s cooldown) |
| `ENTER` | Start game / Restart after game over |
| `ESC` | Return to menu / Quit game |
| `V` | View post-game stats & replay (from the game-over screen) |

## Game Rules
- Destroy asteroids by shooting them to earn 10 points per asteroid
- Survive longer — earn 1 point per second of survival in addition to shooting
- Build hit combos — consecutive kills play ascending musical notes
- Asteroids come in 3 sizes:
  - Large: Splits into 2 medium asteroids when shot
  - Medium: Splits into 2 small asteroids when shot
  - Small: Disappears when shot
- Colliding with any asteroid ends the game
- All game objects wrap around the screen edges
- **Difficulty increases as your score grows** — the asteroid spawn rate speeds up every 100 points, capping out at one new asteroid every 0.20 s

## Project Structure
```
asteroids/                  # Repository root
├── README.md               # This file
├── main.py                 # Entry point, game loop, event handling
├── player.py               # Player ship logic, thrust, and exhaust particles
├── asteroid.py             # Asteroid class and splitting behavior
├── asteroidfield.py        # Asteroid spawning with adaptive difficulty
├── shot.py                 # Projectile logic and rendering
├── circleshape.py          # Base class for circular game objects
├── constants.py            # All tunable settings (single source of truth)
├── logger.py               # JSONL game state and event logging
├── stats.py                # Post-game stats computation from JSONL logs
├── replay.py               # Post-game trajectory replay & stats screen
├── hyperdrive.py           # Star Wars-style warp tunnel intro
├── starfield.py            # Twinkling star background
├── menu.py                 # Dynamic menu system with auto-layout
├── leaderboard.py          # Persistent high score leaderboard
├── audio.py                # Hit-combo SFX engine (pentatonic scale)
├── music.py                # Procedural background music sequencer
├── paths.py                # Resource/data path resolution (source vs. bundled .app)
├── build_app.sh            # Builds dist/Asteroids.app via PyInstaller
├── sfx/                    # Pre-generated sound effect assets
├── music/                  # Pre-generated music track assets
├── tests/                  # Unit tests (player, leaderboard, difficulty, stats)
├── pyproject.toml          # Project metadata and dependencies
├── uv.lock                 # Dependency lock file
└── .python-version         # Python version specification
```

## Configuration
All tunable game settings are in `constants.py`. Groups of interest:

### Core Settings
- Screen dimensions (default: 1280×720)
- Player speed, rotation speed, and shoot cooldown
- Asteroid spawn rate, sizes, and split behavior

### Visual Effects
- Exhaust particles: lifetime, size, spread angle, emission rate, color palette
- Explosion particles: lifetime, speed, size, counts per asteroid class
- Starfield: count, size, color, twinkle speed
- Hyperdrive: duration, star count, field of view, ship fly-in time

### Audio
- `AUDIO_SAMPLE_RATE`, `AUDIO_COMBO_TIMEOUT` — combo SFX timing
- `AUDIO_SCALE_A_MINOR_PENTATONIC` — combo note frequencies (Hz)
- `MUSIC_BPM`, `MUSIC_STEPS_PER_BAR` — background music pacing
- `MUSIC_BASS_*`, `MUSIC_CHORD_*` — procedural note roots

### Difficulty
- `DIFFICULTY_SCORE_STEP` — points between each spawn-rate increase (default: 100)
- `DIFFICULTY_MIN_SPAWN_RATE` — fastest allowed spawn interval (default: 0.20 s)

### Leaderboard
- Maximum scores to keep (default: 10)
- Maximum name length (default: 12 characters)

Modify these constants to adjust gameplay behavior and visual effects without touching game logic.

## Logging
The game automatically generates two log files (gitignored by default):
- `game_state.jsonl`: Periodic snapshots of game state (player position, asteroids, shots) every second for up to 16 seconds per session
- `game_events.jsonl`: Event logs for asteroid destruction, splits, and player hits

These files power the post-game replay and stats viewer — press `V` on the game-over screen to see shots fired, accuracy, survival time, and a trajectory replay of the run.

## 🚀 Roadmap & Future Releases

### In Progress
- ✅ **Difficulty progression** — spawn interval halves every 100 points, floored at 0.20 s
- ✅ **Post-game replay & stats viewer** — surfaces the existing `game_state.jsonl` / `game_events.jsonl` logs in a post-game screen, showing a trajectory replay and per-session stats (shots fired, accuracy, survival time). Press `V` on the game-over screen to view it.
- ✅ **Standalone `.app` bundle** — package the game with PyInstaller so it ships as a self-contained macOS app. Run `./build_app.sh` to produce `dist/Asteroids.app`. See [Building a Standalone macOS App](#building-a-standalone-macos-app).

### Future Ideas
- **Enemy UFOs** — restore the original arcade's small and large flying saucers that patrol the field and shoot back at the player; large saucers fire randomly, small ones aim at the ship
- **Power-up drops** — large asteroids occasionally drop collectibles: a timed shield (absorbs one hit), rapid fire (halves shoot cooldown), or spread shot (3-way burst)
- **Cloud leaderboard** — replace the local JSON leaderboard with a lightweight REST backend so scores persist across machines and players can compete globally
- **Pause menu** — `P` key pauses the game and shows a translucent overlay with "Resume" and "Quit to Menu" options; low-effort QoL that any arcade game needs
- **Sound toggle** — in-game `M`/`S` keys to independently mute music and SFX without leaving the game; hooks into the existing `audio_enabled` flag and `stop_music()`/`start_music()` API
- **Wave mode** — alternative to endless spawning: clear a finite wave of large asteroids, earn a 5-second breather, then face a larger wave; each wave adds 2 asteroids and a speed bump; uses the existing `AsteroidField` and difficulty constants with a wave counter overlay
