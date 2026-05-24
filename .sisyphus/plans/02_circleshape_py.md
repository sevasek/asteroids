# Change Document: circleshape.py

## File Purpose
Base class for all circular game objects. Provides common functionality: position, velocity, radius, collision detection, and **screen wrapping**. This is used by Player, Asteroid, and Shot classes.

## Required Changes

### 1. Update Import Statement
**Current:**
```python
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
```

**New:**
```python
import constants  # Import module instead of specific values
```

### 2. Update wrap_position() Method
**Current:**
```python
def wrap_position(self):
    if self.position.x < -self.radius:
        self.position.x = SCREEN_WIDTH + self.radius
    elif self.position.x > SCREEN_WIDTH + self.radius:
        self.position.x = -self.radius
    if self.position.y < -self.radius:
        self.position.y = SCREEN_HEIGHT + self.radius
    elif self.position.y > SCREEN_HEIGHT + self.radius:
        self.position.y = -self.radius
```

**New:**
```python
def wrap_position(self):
    if self.position.x < -self.radius:
        self.position.x = constants.SCREEN_WIDTH + self.radius
    elif self.position.x > constants.SCREEN_WIDTH + self.radius:
        self.position.x = -self.radius
    if self.position.y < -self.radius:
        self.position.y = constants.SCREEN_HEIGHT + self.radius
    elif self.position.y > constants.SCREEN_HEIGHT + self.radius:
        self.position.y = -self.radius
```

## Inter-Module Dependencies

**Dependent Files (inherit from CircleShape):**
- `player.py` - Player ship wraps around screen using `wrap_position()`
- `asteroid.py` - Asteroids wrap around screen using `wrap_position()`
- `shot.py` - Projectiles wrap around screen using `wrap_position()`

**Upstream Dependencies:**
- Depends on `main.py` to have updated `constants.SCREEN_WIDTH` and `constants.SCREEN_HEIGHT` before game objects are instantiated

**Critical Impact:** This single method affects ALL moving game objects. If screen dimensions are wrong, nothing will wrap correctly.

## Testing Notes
- Verify player ship wraps when leaving any screen edge
- Verify asteroids wrap when leaving any screen edge
- Verify shots wrap when leaving any screen edge
- Test with different screen resolutions (e.g., 1920x1080, 1366x768)
- Ensure objects appear exactly at the opposite edge with no gaps
