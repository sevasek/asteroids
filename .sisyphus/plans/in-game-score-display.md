# Work Plan: In-Game Score Display

## TL;DR

> **Quick Summary**: Add a score display in the top center of the screen during gameplay, showing both time-based points (+1/second) and asteroid destruction points (+10 per asteroid).

> **Deliverables**:
> - Score rendered at top center of screen during play
> - Font size consistent with game UI (using existing GAME_OVER_SUBTEXT_SIZE or similar)
> - White text on black background

> **Estimated Effort**: Short
> **Parallel Execution**: N/A (single task)
> **Critical Path**: Add score render → Test in-game display

---

## Context

### Original Request
User wants the player's score displayed in the top centre of the screen during play, including both time points and asteroid points.

### Technical Context
- **Scoring already implemented**: `score` variable in `run_game()` function (main.py:197)
  - Asteroid points: +10 per asteroid in `check_collisions()` (main.py:154)
  - Time points: +1 per second in game loop (main.py:224-226)
- **Current display**: Score only shown on game over screen via `draw_game_over()`
- **Font system**: Uses pygame.font (verified working for menu system)
- **Screen size**: 1280x720 (SCREEN_WIDTH, SCREEN_HEIGHT in constants.py)

### Scope
- **IN**: Add score text rendering during gameplay loop
- **OUT**: No changes to scoring logic, no changes to game over screen

---

## Work Objectives

### Core Objective
Display the player's current score in the top center of the screen while playing.

### Concrete Deliverables
- Score text rendered above the game action
- Positioned at top center of screen
- Shows total score (asteroid points + time points)

### Definition of Done
- [ ] Score visible at top center during active gameplay
- [ ] Score updates in real-time as points are earned

### Must Have
- Score rendered every frame during gameplay
- Positioned at top center (horizontally centered, near top edge)

### Must NOT Have
- No changes to scoring mechanics
- No changes to game over or menu screens

---

## Verification Strategy

### Test Decision
- **Infrastructure exists**: No (no automated tests for UI rendering)
- **Automated tests**: N/A
- **Agent-Executed QA**: Play the game and verify score is visible at top center

---

## Execution Strategy

### Single Task
- Modify `draw()` function in main.py to render score text
- Add score parameter to draw function
- Call updated draw from game loop with current score

---

## TODOs

- [ ] 1. **Add score display to in-game render**

  **What to do**:
  - Add `HUD_SCORE_SIZE = 28` constant to constants.py (pick suitable size)
  - Create helper function `draw_score(screen, score)` in main.py
  - Use pygame.font.Font (system default) to render score
  - Position at (SCREEN_WIDTH // 2, 40) - center x, 40px from top
  - Render as white text: "SCORE: {score}"
  - Modify `draw()` function signature to accept score parameter
  - Update game loop to pass score to draw()

  **Must NOT do**:
  - Don't change scoring logic
  - Don't modify game over screen

  **Recommended Agent Profile**:
  > **Category**: `quick`
    - Reason: Simple, localized single-file modification

  **Parallelization**:
  - **Can Run In Parallel**: N/A (single task)
  - **Blocks**: None
  - **Blocked By**: None (can start immediately)

  **References**:
  - `main.py:197` - score variable initialization in run_game()
  - `main.py:221` - score is updated each frame
  - `main.py:160-168` - draw() function to modify
  - `constants.py:1-3` - SCREEN_WIDTH, SCREEN_HEIGHT for positioning

  **Acceptance Criteria**:
  - [ ] Play game, score visible at top center during gameplay

  **QA Scenarios**:
  ```
  Scenario: Score displayed during active gameplay
    Tool: interactive_bash (run game and observe)
    Preconditions: Game started
    Steps:
      1. Run: cd /Users/paulseville/Documents/GitHub/asteroids && uv run python main.py
      2. Press ENTER to start game
      3. Observe top center of screen while playing
    Expected Result: Score text visible at top center showing point total
    Failure Indicators: No text visible, or text in wrong position

  Scenario: Score updates when asteroids destroyed
    Tool: interactive_bash
    Preconditions: Game started
    Steps:
      1. Start game
      2. Shoot asteroids to earn points
      3. Observe score increase
    Expected Result: Score increments by 10 per asteroid destroyed
    Failure Indicators: Score doesn't change when asteroid destroyed
  ```

  **Commit**: YES
  - Message: `feat(game): display score at top center during gameplay`
  - Files: `constants.py`, `main.py`

---

## Final Verification Wave

> Not needed for this simple single-task change.

---

## Success Criteria

### Verification Commands
```bash
# Run game and visually verify score display
cd /Users/paulseville/Documents/GitHub/asteroids && uv run python main.py
```

### Final Checklist
- [ ] Score visible at top center during gameplay
- [ ] Score includes both time points and asteroid points
- [ ] No changes to scoring logic
- [ ] Game runs without errors