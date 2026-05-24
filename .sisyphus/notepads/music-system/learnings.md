# Music System - Learnings

## 2026-05-05

### Created music.py
- 4 instrument synthesis functions: `synth_kick_808`, `synth_snare`, `synth_bass`, `synth_guitar_chord`
- `MusicSequencer` class with step-based pattern sequencer
- 2 preset patterns: `create_main_riff()` and `create_intensity_riff()`
- Global manager functions: `init_music()`, `update_music()`, `set_music_intensity()`, `is_music_playing()`
- Constants already existed in `constants.py` (lines 108-125)
- Follows same `sndarray.make_sound()` + stereo conversion pattern from `audio.py`
- Uses `numpy` for waveform generation and `pygame.sndarray` for playback
- Fallback defaults included for standalone usage without constants.py
- Verification: `python3 -c "from music import synth_kick_808, init_music; print('OK')"` passes
