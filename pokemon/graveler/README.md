# Graveler (Valley) 5,980
Scripted controller inputs in the emulator, scored with the game's own code. Starts from a saved state at the start of the section after the waterfall (g840.st), not from the start of the course.

Frames are drawn frames (30 per second). Section start = frame 8.
- 45 flute, 73 flute again (second song must be on at least 45 game steps, about 23 frames, before the third Graveler arrives)
- 130 turn toward the Gravelers (cart slides to its left/right limit)
- 318 hold Z and aim, 342 shoot. The photo is taken on the first frame the spin has finished.
- Spin finishes every 39.5 frames, so the exact "first frame" lands best on every other spin.
- Camera (1761.2, -510.5, -154.8), yaw -3.0712, pitch 0.2619. Main 1,100 clear px, others 309 and 306. Bonus 980.

Odds (300 real-scored photos per row, random cart spot within 6 frames, aim error 0.003 / 0.006 rad, errors are a guess)
| Photo taken | 5,970+ | 5,980 | Best |
|---|---|---|---|
| Spin just finished | 8% / 6% | 0.3% / 1% | 5,980 |
| Half a frame later | 0.3% / 1% | 0 | 5,970 |
| One frame later | 0 | 0 | 5,940 |
One frame early: 5,450 to 5,490.

Search: other songs, facings and dance moments gave 5,970 or less. Not a proof. Not tested on console or with added lag.
Tools: tools/ (paths point at /tmp/w; needs the emulator rig in snap-tools). real.py plays inputs, rsc.py scores the photos, cma.py searches, odds.py makes the table.
