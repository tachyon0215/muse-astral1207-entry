# Astral Age Sprint: One Minute of Star Magic

[![make.fun · u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![rank](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/tachyon0215/muse-astral1207-entry/rank.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![reward](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/tachyon0215/muse-astral1207-entry/reward.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)

Entry for the make.fun bounty [Astral Age Sprint: One Minute of Star Magic](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c): a 60-second vertical pilot (540x960, H.264 + AAC) for an 80s New Age space-magic fantasy series, generated end to end by `gen_video.py` — every frame drawn procedurally with Pillow and the synth-pad score synthesized from sine waves in the same program. No borrowed footage, art, music or characters.

## The pilot — "The Traveller and the Star Sigil"

One hooded traveller throughout — teal hood with gold trim, magenta scarf, gold star emblem, crystal staff — so the first and last shots rhyme:

1. Opening: the traveller fills the frame inside a gold sigil ring under a nebula sky.
2. A nebula desert with chrome pyramids under a rising sun.
3. A crystal grove; the great crystal answers the staff.
4. A glowing sigil circle activates underfoot, runes orbiting.
5. A star portal vortex opens, crystals floating at its rim.
6. A chrome star-whale crosses the sky, trailing sparkles.
7. An aurora ridge; the traveller raises the staff and it bursts into starlight.
8. Finale: the opening framing returns, transformed — the traveller before a sunrise portal, crystals at either side.

## Concept selection

Candidates compared against the judge's five points, in order (80s New Age mood; striking original characters/imagery; opening hook; use of runtime; clean postable finish):

- **Chosen — A, The Traveller and the Star Sigil (above):** the only candidate strong on all five — a single memorable lead in shot 1 and shot 8, eight visually distinct set-pieces (desert, crystals, sigil, portal, whale, aurora), and a clear journey arc across the runtime.
- Rejected — B, Crystal Garden meditation: strong mood but static; the runtime point fails — the stills would barely change.
- Rejected — C, Comet chase: fast and varied, but the traveller becomes a minor figure in most stills, weakening character memorability and the opening hook.

## Files

- `video.mp4` — the pilot (60 s, vertical, H.264 + AAC, plain file, under 100 MiB).
- `gen_video.py` — the program that made the video (Pillow frames + synthesized pad score; encode with ffmpeg as in the script's header workflow).
- `keyframes.jpg` — the 8-still sheet (1004x886), made from `video.mp4` with exactly the ffmpeg/ffprobe commands in the bounty RULES.
- `main.py` — the program make.fun runs (Python 3.13, standard library only): copies `keyframes.jpg` to `/output/entry.png` (honouring `$MAKEFUN_OUTPUT_DIR`) and prints that path, after a local gate-cap check.

Run: `python3 main.py` (writes `/output/entry.png`).
