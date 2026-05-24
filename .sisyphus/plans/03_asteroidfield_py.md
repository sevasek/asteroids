# Change Document: asteroidfield.py

## File Purpose
Handles spawning of asteroids at screen edges. Manages spawn timing and determines spawn positions/velocities for new asteroids entering the game.

## Required Changes

### 1. Update Import Statement
**Current:**
```python
from constants import (
    ASTEROID_KINDS,
    ASTEROID_MAX_RADIUS,
    ASTEROID_MIN_RADIUS,
    ASTEROID_SPAWN_RATE_SECONDS,
    SCREEN_HEIGHT,
    SCREEN_WIDTH,
)
```

**New:**
```python
import constants  # Add this import
from constants import (
    ASTEROID_KINDS,
    ASTEROID_MAX_RADIUS,
    ASTEROID_MIN_RADIUS,
    ASTEROID_SPAWN_RATE_SECONDS,
    # Remove SCREEN_HEIGHT and SCREEN_WIDTH from this import
)
```

### 2. Update edges Class Variable
**Current:**
```python
class AsteroidField(pygame.sprite.Sprite):
    edges = [
        [
            pygame.Vector2(1, 0),
            lambda y: pygame.Vector2(-ASTEROID_MAX_RADIUS, y * SCREEN_HEIGHT),
        ],
        [
            pygame.Vector2(-1, 0),
            lambda y: pygame.Vector2(
                SCREEN_WIDTH + ASTEROID_MAX_RADIUS, y * SCREEN_HEIGHT
            ),
        ],
        [
            pygame.Vector2(0, 1),
            lambda x: pygame.Vector2(x * SCREEN_WIDTH, -ASTEROID_MAX_RADIUS),
        ],
        [
            pygame.Vector2(0, -1),
            lambda x: pygame.Vector2(
                x * SCREEN_WIDTH, SCREEN_HEIGHT + ASTEROID_MAX_RADIUS
            ),
        ],
    ]
```

**New:**
```python
class AsteroidField(pygame.sprite.Sprite):
    edges = [
        [
            pygame.Vector2(1, 0),
            lambda y: pygame.Vector2(-ASTEROID_MAX_RADIUS, y * constants.SCREEN_HEIGHT),
        ],
        [
            pygame.Vector2(-1, 0),
            lambda y: pygame.Vector2(
                constants.SCREEN_WIDTH + ASTEROID_MAX_RADIUS, y * constants.SCREEN_HEIGHT
            ),
        ],
        [
            pygame.Vector2(0, 1),
            lambda x: pygame.Vector2(x * constants.SCREEN_WIDTH, -ASTEROID_MAX_RADIUS),
        ],
        [
            pygame.Vector2(0, -1),
            lambda x: pygame.Vector2(
                x * constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT + ASTEROID_MAX_RADIUS
            ),
        ],
    ]
```

**Note:** The lambdas capture `constants` by reference, so when `constants.SCREEN_WIDTH` is updated at runtime, these lambdas will use the new values. This is why we need to import the module rather than the specific values.

## Inter-Module Dependencies

**Upstream Dependencies:**
- `main.py` - Must update `constants.SCREEN_WIDTH` and `constants.SCREEN_HEIGHT` BEFORE `AsteroidField` is instantiated in `init_game()`
- `constants.py` - Provides screen dimensions and asteroid configuration

**Downstream Dependencies:**
- `asteroid.py` - AsteroidField creates instances of Asteroid
- Gameplay depends on asteroids spawning at correct screen edges for balanced difficulty

**Critical Impact:** If screen dimensions are wrong, asteroids will spawn in the wrong locations (e.g., in the middle of the screen instead of at edges), breaking the game flow.

## Testing Notes
- Verify asteroids spawn at all four screen edges in correct proportions
- Verify asteroids spawn just outside the visible screen (at `-ASTEROID_MAX_RADIUS` or `SCREEN_WIDTH/HEIGHT + ASTEROID_MAX_RADIUS`)
- Verify spawn rate remains consistent (0.8 seconds) regardless of screen size
- Test with different resolutions to ensure asteroids always enter from edges
- Verify that no asteroids spawn inside the visible play area
- Check that the velocity rotation (±30 degrees) still works correctly
