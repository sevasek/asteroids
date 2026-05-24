# Game Music System - MIDI-Inspired Soundtrack

## TL;DR

> **Quick Summary**: Create a procedural music system inspired by classic MIDI game soundtracks (Doom, Quake, Jazz Jackrabbit). Synthesize all instruments (808 kick, snare, bass, guitar) using pygame.sndarray - no external files or MIDI dependencies.
>
> **Deliverables**:
> - `music.py`: Instrument synthesis + pattern sequencer
> - Integration in `main.py` game loop
> - Dynamic intensity that responds to combo level
>
> **Estimated Effort**: Medium
> **Parallel Execution**: NO - sequential
> **Critical Path**: Task 1 (instruments) → Task 2 (sequencer) → Task 3 (integration) → Task 4 (QA)

---

## Context

### Original Request
"Okay, now I need some music for this. I want a solid kick drum. Maybe an 808 and a sharp snare. are you the creative type to write a decent game soundtrack that can be played over midi? We need a sick bassline at least. Then maybe some gungy guitar chords. take inspiration from the best midi game soundtracks"

### Musical Direction
**Inspirations**:
- **Doom (1993)** - Bobby Prince: Industrial metal, MIDI guitar, heavy percussion
- **Quake (1996)** - Trent Reznor: Dark ambient, industrial textures
- **Jazz Jackrabbit (1994)** - Michiel van den Bos: Techno/rock fusion, driving basslines

**Style**: A minor pentatonic (matches combo SFX), driving rhythm, industrial/rock fusion

**Instrumentation**:
1. **808 Kick**: Sine wave, pitch envelope 150Hz→50Hz, quick decay
2. **Snare**: White noise + 180Hz tone, sharp attack/decay
3. **Bass**: Sawtooth wave, A minor pentatonic riff
4. **Guitar**: Detuned sawtooth chords with soft-clipping distortion

### Technical Constraints
- NO external audio files
- NO MIDI dependencies (pygame.midi is unreliable)
- Synthesize everything with pygame.sndarray
- Must not impact game performance (<2ms per step)
- Graceful fallback if audio unavailable

---

## Work Objectives

### Core Objective
Create an engaging, dynamic soundtrack that intensifies with player performance (combo level), using procedurally synthesized instruments.

### Concrete Deliverables
- `music.py`: 4 instrument synths + MusicSequencer class + preset patterns
- `constants.py`: MUSIC_* constants (BPM, sample rate, note frequencies)
- `main.py`: Initialize music in run_game(), call update_music() each frame
- Dynamic intensity: Normal riff → Intense riff on high combo

### Definition of Done
- [x] All 4 instruments synthesize correctly
- [x] Sequencer plays 16-step patterns in loop
- [x] Music starts when game starts
- [x] Intensity increases on high combo (≥5 hits)
- [x] No performance impact on game
- [x] Graceful fallback if audio fails

### Must Have
- 808 kick drum (sine wave, pitch envelope)
- Sharp snare (noise + tone)
- Bassline in A minor pentatonic
- "Grungy" guitar chords (detuned, distorted)
- 16-step pattern sequencer
- Two intensity levels (normal/intense)
- Dynamic intensity switching based on combo

### Must NOT Have (Guardrails)
- No external audio files (WAV/MP3)
- No MIDI device dependencies
- No blocking audio calls in game loop
- No more than 2ms CPU time per update
- No memory leaks (clean up sounds after playing)

---

## Execution Strategy

### Sequential Execution

```
Task 1: Add MUSIC_* constants to constants.py [quick]
  ↓
Task 2: Create music.py with instrument synthesis [quick]
  ↓
Task 3: Add pattern sequencer and presets [quick]
  ↓
Task 4: Integrate into main.py game loop [quick]
  ↓
Task 5: Agent QA verification [quick]
  ↓
COMPLETE
```

---

## TODOs

- [x] 1. **Add MUSIC_* constants to constants.py**

  **What to do**:
  Add after AUDIO_* constants:
  ```python
  # Music system
  MUSIC_BPM = 120
  MUSIC_STEPS_PER_BAR = 16
  MUSIC_SAMPLE_RATE = 44100  # Same as audio
  
  # Note frequencies (A minor pentatonic + bass octaves)
  MUSIC_BASS_A2 = 110.0
  MUSIC_BASS_C3 = 130.81
  MUSIC_BASS_D3 = 146.83
  MUSIC_BASS_E3 = 164.81
  MUSIC_BASS_G3 = 196.00
  MUSIC_BASS_A3 = 220.0
  
  # Chord roots
  MUSIC_CHORD_AM = 110.0
  MUSIC_CHORD_C = 130.81
  MUSIC_CHORD_DM = 146.83
  MUSIC_CHORD_EM = 164.81
  ```

  **Acceptance Criteria**:
  - [ ] All MUSIC_* constants present
  - [ ] Can import: `python -c "from constants import MUSIC_BPM; print('OK')"`

  **Commit**: YES (groups with Task 2)

---

- [x] 2. **Create music.py - Instrument Synthesis**

  **What to do**:
  Create `music.py` with these functions:

  ```python
  import numpy as np
  import pygame
  from pygame import sndarray
  from constants import MUSIC_SAMPLE_RATE

  def synth_kick_808(duration=0.5, pitch_start=150, pitch_end=50):
      """808 kick - sine with pitch envelope."""
      t = np.linspace(0, duration, int(MUSIC_SAMPLE_RATE * duration), False)
      pitch = pitch_start * np.exp(-t * 10) + pitch_end
      phase = np.cumsum(2 * np.pi * pitch / MUSIC_SAMPLE_RATE)
      wave = np.sin(phase)
      envelope = np.exp(-t * 0.005)
      return (wave * envelope * 0.9).astype(np.float32)

  def synth_snare(duration=0.2, tone_freq=180):
      """Snare - noise + tone."""
      t = np.linspace(0, duration, int(MUSIC_SAMPLE_RATE * duration), False)
      noise = np.random.uniform(-1, 1, len(t))
      tone = np.sin(2 * np.pi * tone_freq * t)
      wave = noise * 0.7 + tone * 0.3
      envelope = np.exp(-t * 30)
      return (wave * envelope * 0.8).astype(np.float32)

  def synth_bass(freq, duration=0.3):
      """Bass - sawtooth wave."""
      t = np.linspace(0, duration, int(MUSIC_SAMPLE_RATE * duration), False)
      wave = 2 * (t * freq - np.floor(t * freq + 0.5))  # Sawtooth
      envelope = np.exp(-t * 5)
      return (wave * envelope * 0.6).astype(np.float32)

  def synth_guitar_chord(root_freq, duration=0.4, detune=0.02):
      """Guitar chord - detuned saws with distortion."""
      t = np.linspace(0, duration, int(MUSIC_SAMPLE_RATE * duration), False)
      freqs = [root_freq, root_freq * 1.2, root_freq * 1.5]  # Minor triad
      wave = np.zeros(len(t))
      for freq in freqs:
          for offset in [-detune, 0, detune]:
              wave += np.sin(2 * np.pi * freq * (1 + offset) * t) * 0.15
      wave = np.tanh(wave * 2)  # Soft clipping
      envelope = np.exp(-t * 3)
      return (wave * envelope * 0.5).astype(np.float32)

  def make_stereo(mono):
      """Convert mono to stereo."""
      return np.column_stack((mono, mono))
  ```

  **Acceptance Criteria**:
  - [ ] All 4 synth functions work
  - [ ] `python -c "from music import synth_kick_808; print('OK')"`
  - [ ] No syntax errors

  **Commit**: YES (groups with Task 1)

---

- [x] 3. **Add MusicSequencer class and preset patterns**

  **What to do**:
  Add to `music.py`:

  ```python
  class MusicSequencer:
      def __init__(self, bpm=120, steps_per_bar=16):
          self.bpm = bpm
          self.steps_per_bar = steps_per_bar
          self.step_duration = 60.0 / bpm / (steps_per_bar / 4)
          self.patterns = []
          self.current_step = 0
          self.playing = False
          self._step_timer = 0
      
      def add_pattern(self, pattern, loop=True):
          """Pattern: list of (instrument, note, step) tuples."""
          self.patterns.append({'pattern': pattern, 'loop': loop, 'step': 0})
      
      def _play_sound(self, sound_array):
          try:
              stereo = make_stereo(sound_array)
              sound = sndarray.make_sound(stereo)
              sound.play()
          except Exception as e:
              print(f"Music error: {e}")
      
      def update(self, dt):
          if not self.playing:
              return
          self._step_timer += dt
          if self._step_timer >= self.step_duration:
              self._step_timer = 0
              self._play_step(self.current_step)
              self.current_step = (self.current_step + 1) % self.steps_per_bar
      
      def _play_step(self, step):
          for pattern_data in self.patterns:
              for instrument, note, pattern_step in pattern_data['pattern']:
                  if pattern_step % self.steps_per_bar == step:
                      self._trigger(instrument, note)
      
      def _trigger(self, instrument, note):
          if instrument == 'kick':
              self._play_sound(synth_kick_808())
          elif instrument == 'snare':
              self._play_sound(synth_snare())
          elif instrument == 'bass':
              from constants import MUSIC_BASS_A2, MUSIC_BASS_C3, MUSIC_BASS_D3, MUSIC_BASS_E3, MUSIC_BASS_G3
              freqs = {'A2': MUSIC_BASS_A2, 'C3': MUSIC_BASS_C3, 'D3': MUSIC_BASS_D3, 
                       'E3': MUSIC_BASS_E3, 'G3': MUSIC_BASS_G3}
              self._play_sound(synth_bass(freqs.get(note, MUSIC_BASS_A2), 
                                         duration=self.step_duration * 2))
          elif instrument == 'guitar':
              from constants import MUSIC_CHORD_AM, MUSIC_CHORD_EM
              freqs = {'Am': MUSIC_CHORD_AM, 'Em': MUSIC_CHORD_EM}
              self._play_sound(synth_guitar_chord(freqs.get(note, MUSIC_CHORD_AM),
                                                  duration=self.step_duration * 2))
  ```

  **Preset Patterns**:
  ```python
  def create_main_riff():
      pattern = []
      # Kick on 0, 4, 8, 12
      for i in [0, 4, 8, 12]:
          pattern.append(('kick', None, i))
      # Snare on 4, 12
      for i in [4, 12]:
          pattern.append(('snare', None, i))
      # Bass riff
      bass = [('A2', 0), ('A2', 2), ('C3', 4), ('D3', 6),
              ('E3', 8), ('E3', 9), ('D3', 10), ('C3', 12), ('A2', 14)]
      for note, step in bass:
          pattern.append(('bass', note, step))
      # Guitar on 0, 8
      pattern.append(('guitar', 'Am', 0))
      pattern.append(('guitar', 'Em', 8))
      return pattern

  def create_intensity_riff():
      pattern = []
      # Faster kick
      for i in range(0, 16, 2):
          pattern.append(('kick', None, i))
      # Snare on 4, 8, 12
      for i in [4, 8, 12]:
          pattern.append(('snare', None, i))
      # Driving bass
      bass = [('A2', i) for i in range(16)]  # Simplified - full pattern in implementation
      for note, step in bass:
          pattern.append(('bass', note, step))
      # Guitar every downbeat
      for i in [0, 4, 8, 12]:
          pattern.append(('guitar', 'Am', i))
      return pattern
  ```

  **Global Manager Functions**:
  ```python
  _music = None

  def init_music():
      global _music
      _music = MusicSequencer(bpm=120)
      _music.add_pattern(create_main_riff())
      _music.playing = True
      return _music

  def update_music(dt):
      if _music:
          _music.update(dt)

  def set_music_intensity(level):
      if _music:
          _music.patterns.clear()
          if level >= 1:
              _music.add_pattern(create_intensity_riff())
          else:
              _music.add_pattern(create_main_riff())
  ```

  **Acceptance Criteria**:
  - [ ] MusicSequencer class works
  - [ ] Patterns play in loop
  - [ ] `python -c "from music import init_music, update_music; print('OK')"`

  **Commit**: YES (groups with Task 1-2)

---

- [x] 4. **Integrate music into main.py**

  **What to do**:

  **Step 4.1**: Add imports to main.py
  ```python
  from music import init_music, update_music, set_music_intensity
  ```

  **Step 4.2**: Initialize music in run_game()
  After audio init, before combo_tracker:
  ```python
  # Initialize music
  if audio_enabled:
      music = init_music()
  else:
      music = None
  ```

  **Step 4.3**: Update music in game loop
  In run_game() main loop, after starfield.update(dt):
  ```python
  if music:
      update_music(dt)
  ```

  **Step 4.4**: Link intensity to combo
  In check_collisions(), after playing hit sound:
  ```python
  if audio_enabled:
      combo_pos, root_freq = combo_tracker.on_hit(...)
      hit_sound = HitSound(combo_pos, root_freq)
      hit_sound.play()
      # Update music intensity based on combo
      if music and combo_pos >= 5:
          set_music_intensity(1)
      elif music:
          set_music_intensity(0)
  ```

  **Acceptance Criteria**:
  - [ ] Music starts when game starts
  - [ ] Music updates each frame
  - [ ] Intensity increases on combo ≥5
  - [ ] No errors if audio disabled

  **Commit**: YES

---

- [x] 5. **Agent QA verification**

  **What to do**:
  1. Launch game
  2. Verify music plays
  3. Shoot asteroids rapidly to build combo
  4. Verify music intensifies on high combo
  5. Verify no performance issues

  **Acceptance Criteria**:
  - [ ] Music audible when game runs
  - [ ] Kick, snare, bass, guitar all audible
  - [ ] Intensity changes on high combo
  - [ ] No audio glitches
  - [ ] Game runs at 60 FPS

  **Commit**: NO (QA only)

---

## Commit Strategy

- **Commit 1** (Tasks 1-3): `feat(music): add procedural music system with 4 instruments and sequencer`
  - Files: `constants.py`, `music.py`

- **Commit 2** (Task 4): `feat(music): integrate music system into game loop with dynamic intensity`
  - Files: `main.py`

---

## Success Criteria

### Verification Commands
```bash
python -c "from music import synth_kick_808, init_music; print('OK')"
uv run python main.py  # Should hear music immediately
```

### Final Checklist
- [ ] All 4 instruments synthesize correctly
- [ ] Sequencer plays patterns in 16-step loop
- [ ] Music starts with game
- [ ] Intensity responds to combo level
- [ ] No performance degradation
- [ ] Graceful fallback if audio unavailable
