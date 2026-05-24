# Change Document: hyperdrive.py

## File Purpose
Implements the Star Wars-style hyperdrive intro animation. Features a warp tunnel effect with stars streaking from center, and a ship that flies in from the distance. This is the most complex visual effect in the game.

## Required Changes

### 1. Update Import Statement
**Current:**
```python
from constants import (
    HYPERDRIVE_DURATION,
    HYPERDRIVE_STAR_COUNT,
    HYPERDRIVE_FOV,
    HYPERDRIVE_SHIP_FLY_IN_TIME,
    HYPERDRIVE_COLOR,
    HYPERDRIVE_TRANSITION_TIME,
    HYPERDRIVE_WARP_START_TIME,
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
)
```

**New:**
```python
import constants  # Add this import
from constants import (
    HYPERDRIVE_DURATION,
    HYPEROID_STAR_COUNT,
    HYPERDRIVE_FOV,
    HYPERDRIVE_SHIP_FLY_IN_TIME,
    HYPERDRIVE_COLOR,
    HYPERDRIVE_TRANSITION_TIME,
    HYPERDRIVE_WARP_START_TIME,
    # Remove SCREEN_WIDTH and SCREEN_HEIGHT
)
```

### 2. Update HyperdriveStar.get_screen_position()
**Current:**
```python
def get_screen_position(self):
    if self.z <= 0:
        return None, None, 0

    radius = self.initial_radius * (200 / max(self.z, 1))
    x = math.cos(self.angle) * radius
    y = math.sin(self.angle) * radius

    scale = HYPERDRIVE_FOV / self.z
    screen_x = x * scale + SCREEN_WIDTH // 2
    screen_y = y * scale + SCREEN_HEIGHT // 2
    size = max(1, int(3 * scale / 20))
    return screen_x, screen_y, size
```

**New:**
```python
def get_screen_position(self):
    if self.z <= 0:
        return None, None, 0

    radius = self.initial_radius * (200 / max(self.z, 1))
    x = math.cos(self.angle) * radius
    y = math.sin(self.angle) * radius

    scale = HYPERDRIVE_FOV / self.z
    screen_x = x * scale + constants.SCREEN_WIDTH // 2
    screen_y = y * scale + constants.SCREEN_HEIGHT // 2
    size = max(1, int(3 * scale / 20))
    return screen_x, screen_y, size
```

### 3. Update Hyperdrive._get_surface()
**Current:**
```python
def _get_surface(self):
    if self._star_surface is None:
        self._star_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
    return self._star_surface
```

**New:**
```python
def _get_surface(self):
    if self._star_surface is None:
        self._star_surface = pygame.Surface((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT), pygame.SRCALPHA)
    return self._star_surface
```

### 4. Update Hyperdrive._init_transition_stars()
**Current:**
```python
def _init_transition_stars(self, starfield):
    for star in starfield.stars:
        x = star.position.x - SCREEN_WIDTH / 2
        y = star.position.y - SCREEN_HEIGHT / 2
        z = HYPERDRIVE_FOV
        self.transition_stars.append({
            "x": x,
            "y": y,
            "z": z,
            "base_size": star.size,
            "original_x": star.position.x,
            "original_y": star.position.y,
        })
```

**New:**
```python
def _init_transition_stars(self, starfield):
    for star in starfield.stars:
        x = star.position.x - constants.SCREEN_WIDTH / 2
        y = star.position.y - constants.SCREEN_HEIGHT / 2
        z = HYPERDRIVE_FOV
        self.transition_stars.append({
            "x": x,
            "y": y,
            "z": z,
            "base_size": star.size,
            "original_x": star.position.x,
            "original_y": star.position.y,
        })
```

### 5. Update Hyperdrive.draw() - Two Locations
**Current (Line 124-125):**
```python
screen_x = star["x"] * scale + SCREEN_WIDTH // 2
screen_y = star["y"] * scale + SCREEN_HEIGHT // 2
```

**New:**
```python
screen_x = star["x"] * scale + constants.SCREEN_WIDTH // 2
screen_y = star["y"] * scale + constants.SCREEN_HEIGHT // 2
```

### 6. Update Hyperdrive._draw_ship()
**Current:**
```python
def _draw_ship(self, screen):
    center_x = SCREEN_WIDTH // 2
    center_y = SCREEN_HEIGHT // 2
    base_size = 20
    scaled_size = int(base_size * self.ship_scale)

    if scaled_size < 1:
        return

    forward = pygame.Vector2(0, 1)
    right = pygame.Vector2(0, 1).rotate(90) * scaled_size / 1.5

    a = pygame.Vector2(center_x, center_y) + forward * scaled_size
    b = pygame.Vector2(center_x, center_y) - forward * scaled_size - right
    c = pygame.Vector2(center_x, center_y) - forward * scaled_size + right
```

**New:**
```python
def _draw_ship(self, screen):
    center_x = constants.SCREEN_WIDTH // 2
    center_y = constants.SCREEN_HEIGHT // 2
    base_size = 20
    scaled_size = int(base_size * self.ship_scale)

    if scaled_size < 1:
        return

    forward = pygame.Vector2(0, 1)
    right = pygame.Vector2(0, 1).rotate(90) * scaled_size / 1.5

    a = pygame.Vector2(center_x, center_y) + forward * scaled_size
    b = pygame.Vector2(center_x, center_y) - forward * scaled_size - right
    c = pygame.Vector2(center_x, center_y) - forward * scaled_size + right
```

## Inter-Module Dependencies

**Upstream Dependencies:**
- `main.py` - Creates Hyperdrive instance and must have screen dimensions updated first
- `starfield.py` - Provides transition stars via `_init_transition_stars()`
- `constants.py` - Provides HYPERDRIVE_* configuration parameters

**Visual Flow:**
1. Static starfield from `starfield.py` is visible
2. Hyperdrive captures star positions and warps them toward center (transition phase)
3. Warp stars appear and streak from center (hyperdrive phase)
4. Ship flies in from center (final phase)

**Critical Timing:** The `transition_stars` are calculated relative to screen center at initialization. If screen dimensions are wrong, the transition won't align with the actual starfield positions.

## Testing Notes
- Verify transition stars start from their original starfield positions
- Verify warp stars emanate from exact screen center
- Verify ship appears centered when flying in
- Check that animation timing (3 seconds) remains consistent
- Test on different aspect ratios - stars should still emanate from center
- Verify the warp effect fills the entire screen regardless of resolution
- On wide screens (ultra-wide), verify the effect still looks centered
- Ensure the hyperdrive sound effect timing remains synced with visuals
