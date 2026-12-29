# Electrode 5250 (Tunnel)
Score = (1000 size + 1200 explode pose) x 2 + 850 same-Pokemon = 5250, tying the WR video (stQYkdXLago). Roundy's saved photo re-scores as 5230 (+830).
Made in an emulator with controller inputs in one unbroken run from the Tunnel start, scored by the game's own code. Not tried by a person or on console.

## Best found
- Pair: the standing Electrode in front (A) and the rolling one that explodes by itself (D). ~1.9 million simulated photos of this pair (own fast copy of the scorer, usually within 10 points), best checked with ~15,000 real-scored photos: none above 5250. 5260 needs 630 clear pixels on the back one, best found 628. Not a proof.
- Third Electrode: ~480,000 simulated photos over the area with all 4 Electrodes, no useful photo with three.

## Setup (30 fps frames, 0 = cart restarts from its third stop)
- Hold R from before the cart starts moving, camera untouched. The rolling Electrode stops the cart three times; the third stop (progress 1.3006) lasts 97 frames and is the same every time, also with emulated lag. Starting R late (3 s) or moving the camera changes the stops.
- -3: throw a pester ball at A while still stopped. It hits ~32 frames later.
- 0 to ~44: keep R held (emulator needed 44 frames; plain 44 gives 5230-5240, a 3-frame gap at 9-11 with release at 47 gave 5250).
- Turn left to face both, zoom, aim yaw -1.4585, pitch -0.03 (crosshair just inside the right edge of A).
- ~166 (5.5 s): press A when D is at its biggest (white/pink with rays). One frame early ~5170, one late ~5150 (best aim).
## Dash error at the best aim: 1 short 5210, 2 short 5150, 1 long 5210-5220, 2 long 5200, 4 long 5170, 7 long 5110.
## Odds (simulated, error sizes guessed)
| | 5200+ | 5230+ | 5240+ | 5250 |
|---|---|---|---|---|
| exact frames, ~1 px aim | 95% | 62% | 13% | 0% |
| same, cart in the ideal spot (~2 units further back) | ~100% | 46-70% | 33-57% | ~6% |
| dash off ~1 frame, photo ~0.5 | 36% | 9% | 1.6% | 0% |
| dash off ~2, photo ~1 | 14% | 1.6% | 0% | 0% |
tools/ needs the rig from snap-tools (scripts expect /tmp/w).

## BizHawk run with smooth stick (2026-12-24, newest, use this one)
bizhawk/Electrode5250.bk2 and Electrode5250-run.mp4. One unbroken run, in-game Camera Check shows 5250. Stick never above 50, changes by at most ~7 per input (60 a second), no quick reversals. electrode_5250_run.mp4 is the older, jerky one.
Frames after the cart restarts from the third stop (832 in the scripts): throw at -1, start the slow left turn at +4 (still holding R), let go of R at +38, zoom at +103, press A at +169.5. Final aim yaw -1.458, pitch -0.0365. The three stops are the same in BizHawk as in the old rig.

## How consistent can it be (2026-12-24)
- About 250 route variations (R press time, letting go, turn time, looks during the bumps): none puts the cart in the 5250 spot by itself.
- With the cart and timing perfect, ~1 px aim error gives 5250 at most ~35-40% of the time.
- 5240 is much more forgiving: with the cart in the right spot, most aims in a box of about +-.002 yaw, +-.012 pitch give 5240+.
- 30 BizHawk runs of this route with random errors (guessed: throw 2 frames, turn 2, R 1, photo 0.7, aim ~1 px): 5200+ 9, 5230+ 3, 5240 2, 5250 0. The pester ball missed in about 6.
- Lag was only tested in the old rig (5070-5190 when the throw hit), not in BizHawk.
Scripts: bizhawk/tools (sm.py = the smooth run, gr.py = aim grid, full.py = full replay).

## RNG seed test (2026-12-24, BizHawk)
Seed (RAM 0x80040F40) rewritten in the menu before the course loads: original (1), 12345678, DEADBEEF, CAFE1234, 0BADF00D.
- The three cart stops are the same on all 5: progress .97486, 1.13893, 1.30061, restart within about 1 frame (30 fps) (831-832 in the script count).
- Exact same inputs: 5250 on the original seed; 2070, 5160, 5130, 5130 on the others (cart a few units off and/or explosion frame off).
- Aim adjusted live, few tries each: 5250 on 12345678; 5240 on DEADBEEF and CAFE1234; 5230 on 0BADF00D (one try only).
- Photos from each seed re-scored by the real scorer over a grid of cart spots and aims (simulated, not played): 5250 exists on all 5, with equally many good aims.
Scripts: bizhawk/tools/sd.py, sds.py, tune.py, gs.py.
