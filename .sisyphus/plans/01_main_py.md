# Change Document: main.py

## File Purpose
Entry point of the Asteroids game. Handles display initialization, game loop orchestration, and coordinates between all subsystems.

## Required Changes

### 1. Add Import for constants Module
**Current:**
```python
from constants import (
    AUDIO_SAMPLE_RATE,
    EXHAUST_COLORS,
    ...
    SCREEN_WIDTH,  # This import needs to be removed
    SCREEN_HEIGHT,  # This import needs to be removed
)
```

**New:**
```python
import constants  # Add this line
from constants import (
    AUDIO_SAMPLE_RATE,
    EXHAUST_COLORS,
    ...  # Keep all other imports
    # Remove SCREEN_WIDTH and SCREEN_HEIGHT from this import
)
```

### 2. Update Display Initialization
**Current:**
```python
def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
```

**New:**
```python
def main():
    pygame.init()
    
    # Support fullscreen via command line argument
    fullscreen = "--fullscreen" in sys.argv or "-f" in sys.argv
    
    if fullscreen:
        screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
    else:
        screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
    
    # CRITICAL: Update the constants module with actual screen size
    # This propagates to all other files that reference constants.SCREEN_WIDTH/HEIGHT
    constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT = screen.get_size()
```

### 3. Update init_game() Function
**Current:**
```python
def init_game():
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    AsteroidField()
    return player
```

**New:**
```python
def init_game():
    player = Player(constants.SCREEN_WIDTH / 2, constants.SCREEN_HEIGHT / 2)
    AsteroidField()
    return player
```

### 4. Update draw_score() Function
**Current:**
```python
def draw_score(screen, score):
    global _hud_font
    if _hud_font is None:
        _hud_font = pygame.font.Font(None, HUD_SCORE_SIZE)
    text = _hud_font.render(f"SCORE: {score}", True, "white")
    text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, 40))
    screen.blit(text, text_rect)
```

**New:**
```python
def draw_score(screen, score):
    global _hud_font
    if _hud_font is None:
        _hud_font = pygame.font.Font(None, HUD_SCORE_SIZE)
    text = _hud_font.render(f"SCORE: {score}", True, "white")
    text_rect = text.get_rect(center=(constants.SCREEN_WIDTH // 2, 40))  # Updated
    screen.blit(text, text_rect)
```

## Inter-Module Dependencies

This change is the **anchor point** for all other changes:
- `constants.SCREEN_WIDTH` and `constants.SCREEN_HEIGHT` are set here at runtime
- `asteroidfield.py` uses these values via lambdas in class-level `edges` definition
- `circleshape.py` uses these in `wrap_position()` for ALL game objects (Player, Asteroid, Shot)
- `starfield.py` uses these to position stars randomly across the screen
- `hyperdrive.py` uses these for projection calculations during warp animation
- `menu.py` uses these for centering all UI elements

**Execution Order:** This file's changes must be completed first because it initializes the screen and updates the constants that all other modules depend on.

## Testing Notes
- Test with `--fullscreen` flag to ensure fullscreen mode works
- Test without flag to ensure windowed mode still works at 1280x720
- Verify that stars spawn across the entire screen in fullscreen
- Verify that asteroids spawn at all edges of the screen
- Verify that screen wrapping works correctly at screen boundaries
