# Project Report: Asteroids

**A fully functional clone of the classic 1979 Atari Asteroids arcade game**, built with Pygame and Python 3.13+. This is a polished, feature-rich implementation that goes beyond a basic clone with modern enhancements like particle effects, persistent leaderboards, and procedurally generated audio.

---

## Outcome

### Core Deliverables
- **Authentic Gameplay**: Faithful recreation of Asteroids mechanics—rotatable ship, projectile shooting, destructible asteroids that split into smaller pieces, and screen wrapping
- **Visual Polish**: Star Wars-inspired hyperdrive intro animation, twinkling starfield background, particle-based exhaust trails, and explosion effects
- **Progressive Difficulty**: Asteroids spawn every 0.8 seconds from random screen edges, with three size tiers (large → medium → small)
- **Score System**: Points for destroying asteroids (+10 per hit) plus survival bonuses (+1 per second alive)
- **Persistent Leaderboard**: Top 10 high scores stored in JSON with player names (up to 12 characters)

### Bonus Features
- Dynamic menu system with auto-layout that adapts to any resolution
- Comprehensive logging system capturing game state snapshots and events in JSONL format
- Audio system with procedurally generated background music and sound effects

---

## Design

### Architecture Pattern
Classic game loop with sprite groups and component-based design

### Key Design Decisions

| Component | Responsibility |
|-----------|---------------|
| `CircleShape` | Abstract base class providing position, velocity, radius, collision detection, and screen wrapping |
| `Player` | Ship controls (WASD), exhaust particle system, triangle-circle collision for hit detection |
| `Asteroid` | Hierarchical splitting behavior—large asteroids fracture into 2 medium, medium into 2 small |
| `Shot` | Projectile lifecycle with automatic cleanup |
| `AsteroidField` | Spawns asteroids at screen edges with randomized trajectories |
| `StarField` / `Hyperdrive` | Visual effects layer—twinkling background stars and warp tunnel animation |
| `Menu` | Auto-layout system for UI elements with section-based positioning (top/middle/bottom) |
| `Leaderboard` | JSON persistence layer for high scores |
| `Logger` | JSONL-based telemetry for debugging and analytics |

### Collision System
- Player uses **triangle-circle collision** (accurate ship geometry)
- Asteroids and shots use **circle-circle collision** (performance-optimized)
- Exhaust particles are visual-only (no collision)

### State Management
Simple state machine in `main.py` handles: Main Menu → Hyperdrive → Gameplay → Game Over → (Leaderboard Entry) → Retry/Menu

---

## Technology Stack

### Core
- **Language**: Python 3.13+
- **Game Engine**: Pygame 2.6.1
- **Math/Physics**: NumPy ≥1.24.0

### Development Tools
- **Package Manager**: `uv` (recommended) with `uv.lock` for reproducible builds
- **Linter/Formatter**: Ruff (line-length 88, rules: E, F, W, I)
- **Testing**: Python unittest (2 test files: player and leaderboard)

### Audio
- Procedurally generated music using A minor pentatonic scale
- Real-time audio synthesis at 44.1kHz sample rate
- Combo system with escalating musical phrases
- MP3 sound effects for hyperdrive

### Data Persistence
- `leaderboard.json` — Persistent high scores
- `game_state.jsonl` — Game state snapshots (16s max per session)
- `game_events.jsonl` — Event stream (hits, splits, shots)

### Project Structure
```
20 Python modules | ~1,800 LOC | 2 test files | Config-driven gameplay
```

---

## Code Quality Assessment

- Type-safe patterns (no `as any` or `@ts-ignore` equivalents)
- Comprehensive constants file for tunable gameplay parameters
- Clean separation of concerns (rendering, logic, persistence)
- Gitignored build artifacts and game logs

This is a **well-architected, production-quality game project** demonstrating solid software engineering principles—modular design, separation of concerns, configurability, and observability through logging.

---

*Report generated on 2026-05-06*
