# Change Document: starfield.py

## File Purpose
Renders the twinkling star background that appears behind all game elements. Creates a randomized field of stars with varying sizes and twinkle effects.

## Required Changes

### 1. Update Import Statement
**Current:**
```python
from constants import STAR_COUNT, STAR_COLOR, STAR_MIN_SIZE, STAR_MAX_SIZE, STAR_TWINKLE_SPEED, SCREEN_WIDTH, SCREEN_HEIGHT
```

**New:**
```python
import constants  # Add this import
from constants import STAR_COUNT, STAR_COLOR, STAR_MIN_SIZE, STAR_MAX_SIZE, STAR_TWINKLE_SPEED
# Remove SCREEN_WIDTH and SCREEN_HEIGHT from this import
```

### 2. Update Star.__init__() Method
**Current:**
```python
class Star:
    def __init__(self):
        self.position = pygame.Vector2(
            random.uniform(0, SCREEN_WIDTH),
            random.uniform(0, SCREEN_HEIGHT)
        )
        self.size = random.randint(STAR_MIN_SIZE, STAR_MAX_SIZE)
        self.phase_offset = random.uniform(0, 2 * math.pi)
```

**New:**
```python
class Star:
    def __init__(self):
        self.position = pygame.Vector2(
            random.uniform(0, constants.SCREEN_WIDTH),
            random.uniform(0, constants.SCREEN_HEIGHT)
        )
        self.size = random.randint(STAR_MIN_SIZE, STAR_MAX_SIZE)
        self.phase_offset = random.uniform(0, 2 * math.pi)
```

### 3. Update StarField._get_surface() Method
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

## Inter-Module Dependencies

**Upstream Dependencies:**
- `main.py` - Creates `StarField` instance and must have updated screen dimensions first
- `constants.py` - Provides STAR_COUNT, colors, and twinkle settings

**Downstream Dependencies:**
- `hyperdrive.py` - Imports stars from StarField during transition initialization (`_init_transition_stars`)
- `menu.py` - Receives starfield reference for drawing behind menus
- `main.py` - Uses starfield for all background rendering

**Special Relationship with Hyperdrive:**
The `hyperdrive.py` module has a special interaction with `starfield.py`. In `Hyperdrive._init_transition_stars()`, it takes the stars from the StarField and calculates their relative positions from screen center. This ensures continuity when transitioning from the starfield to the hyperdrive warp effect.

**Note:** Star positions are fixed at StarField initialization time. If screen dimensions change after StarField is created (e.g., toggling fullscreen mid-game), stars would be positioned incorrectly. For this reason, StarField should be recreated if the screen size changes.

## Testing Notes
- Verify stars are distributed across the entire screen area (not just top-left 1280x720)
- Verify stars don't appear outside the visible screen bounds
- Verify the star surface is created with correct dimensions (should fill the entire screen)
- Test twinkle effect works at all screen sizes
- With 100 stars, verify they appear uniformly distributed (not clustered)
- Check that the background remains black where there are no stars
- In fullscreen, verify stars exist across the entire monitor area
- Verify stars don't disappear or become cut off at screen edges
