# Change Document: menu.py

## File Purpose
Dynamic menu system with auto-layout that positions UI elements (text labels, scores, prompts) in three sections: top, middle, and bottom. Handles main menu, game over screen, and leaderboard display.

## Required Changes

### 1. Update Import Statement
**Current:**
```python
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, MENU_DEFAULT_FONT_SIZE, MENU_SECTION_PADDING, MENU_ELEMENT_PADDING
```

**New:**
```python
import constants  # Add this import
from constants import MENU_DEFAULT_FONT_SIZE, MENU_SECTION_PADDING, MENU_ELEMENT_PADDING, MENU_HORIZONTAL_MARGIN
# Remove SCREEN_WIDTH and SCREEN_HEIGHT from this import
```

### 2. Update Menu.draw() Method
**Current:**
```python
def draw(self, screen, starfield=None, middle_pairs=False):
    screen.fill("black")
    if starfield:
        starfield.draw(screen)

    font_getter = self._get_font

    top_height = self.top.get_height(font_getter)
    middle_height = self.middle.get_height(font_getter)
    bottom_height = self.bottom.get_height(font_getter)

    total_section_padding = MENU_SECTION_PADDING * 2
    available_height = SCREEN_HEIGHT - top_height - middle_height - bottom_height - total_section_padding
    middle_start_y = SCREEN_HEIGHT // 2 - middle_height // 2
```

**New:**
```python
def draw(self, screen, starfield=None, middle_pairs=False):
    screen.fill("black")
    if starfield:
        starfield.draw(screen)

    font_getter = self._get_font

    top_height = self.top.get_height(font_getter)
    middle_height = self.middle.get_height(font_getter)
    bottom_height = self.bottom.get_height(font_getter)

    total_section_padding = MENU_SECTION_PADDING * 2
    available_height = constants.SCREEN_HEIGHT - top_height - middle_height - bottom_height - total_section_padding
    middle_start_y = constants.SCREEN_HEIGHT // 2 - middle_height // 2
```

### 3. Update Menu._draw_section() Method
**Current:**
```python
def _draw_section(self, screen, section: MenuSection, start_y: int, font_getter):
    y = start_y
    for element in section.elements:
        font = font_getter(element.font_size)
        text_surface = font.render(element.text, True, element.color)
        if element.x_offset is not None:
            x = SCREEN_WIDTH // 2 + element.x_offset
            rect = text_surface.get_rect(center=(x, y + text_surface.get_height() // 2))
        else:
            rect = text_surface.get_rect(center=(SCREEN_WIDTH // 2, y + text_surface.get_height() // 2))
        screen.blit(text_surface, rect)
        y += text_surface.get_height() + section.padding
```

**New:**
```python
def _draw_section(self, screen, section: MenuSection, start_y: int, font_getter):
    y = start_y
    for element in section.elements:
        font = font_getter(element.font_size)
        text_surface = font.render(element.text, True, element.color)
        if element.x_offset is not None:
            x = constants.SCREEN_WIDTH // 2 + element.x_offset
            rect = text_surface.get_rect(center=(x, y + text_surface.get_height() // 2))
        else:
            rect = text_surface.get_rect(center=(constants.SCREEN_WIDTH // 2, y + text_surface.get_height() // 2))
        screen.blit(text_surface, rect)
        y += text_surface.get_height() + section.padding
```

### 4. Update Menu._draw_section_down() Method
**Current:**
```python
def _draw_section_down(self, screen, section: MenuSection, start_y: int, font_getter):
    y = start_y
    for element in section.elements:
        font = font_getter(element.font_size)
        text_surface = font.render(element.text, True, element.color)
        if element.x_offset is not None:
            x = SCREEN_WIDTH // 2 + element.x_offset
            rect = text_surface.get_rect(center=(x, y + text_surface.get_height() // 2))
        else:
            rect = text_surface.get_rect(center=(SCREEN_WIDTH // 2, y + text_surface.get_height() // 2))
        screen.blit(text_surface, rect)
        y += text_surface.get_height() + section.padding
```

**New:**
```python
def _draw_section_down(self, screen, section: MenuSection, start_y: int, font_getter):
    y = start_y
    for element in section.elements:
        font = font_getter(element.font_size)
        text_surface = font.render(element.text, True, element.color)
        if element.x_offset is not None:
            x = constants.SCREEN_WIDTH // 2 + element.x_offset
            rect = text_surface.get_rect(center=(x, y + text_surface.get_height() // 2))
        else:
            rect = text_surface.get_rect(center=(constants.SCREEN_WIDTH // 2, y + text_surface.get_height() // 2))
        screen.blit(text_surface, rect)
        y += text_surface.get_height() + section.padding
```

### 5. Update Menu._draw_section_pairs() Method - Three Locations
**Current (Lines 144, 147, 157, 159):**
```python
if element1.x_offset is not None:
    x1 = SCREEN_WIDTH // 2 + element1.x_offset
else:
    x1 = SCREEN_WIDTH // 2

if element2.x_offset is not None:
    x2 = SCREEN_WIDTH // 2 + element2.x_offset
else:
    x2 = SCREEN_WIDTH // 2
```

**New:**
```python
if element1.x_offset is not None:
    x1 = constants.SCREEN_WIDTH // 2 + element1.x_offset
else:
    x1 = constants.SCREEN_WIDTH // 2

if element2.x_offset is not None:
    x2 = constants.SCREEN_WIDTH // 2 + element2.x_offset
else:
    x2 = constants.SCREEN_WIDTH // 2
```

## Inter-Module Dependencies

**Upstream Dependencies:**
- `main.py` - Calls Menu.draw() from multiple functions:
  - `draw_start_menu()` - Main menu with high scores
  - `draw_game_over()` - Game over screen
  - `get_player_name()` - Name entry for leaderboard
- `constants.py` - Provides MENU_* layout constants

**Layout System:**
- **Top section**: Title and subtitle
- **Middle section**: Dynamic content (high scores list, name entry)
- **Bottom section**: Action prompts ("Press ENTER to start")
- Uses `x_offset` in MenuElement for paired columns (e.g., name and score in leaderboard)

**Critical Rendering:** The menu system is responsible for ALL non-gameplay UI. If screen dimensions are wrong, menus will be off-center, cut off, or positioned incorrectly.

## Testing Notes
- Verify "ASTEROIDS" title appears centered horizontally at top
- Verify high scores table is centered with proper name/score columns
- Verify "Press ENTER to start" appears at bottom center
- Test with different resolutions - menus should always be centered
- Test long player names (12 characters) don't overflow screen edges
- Verify Game Over screen centers "GAME OVER" and score text
- Test leaderboard with 10 entries - should fit vertically without overlap
- On ultra-wide monitors, verify content remains centered (not stretched to edges)
- Test menu navigation (ESC to return to menu) - screen should clear properly
