# Dugtrio 4910 (Tunnel)

Score: (990 size + 1000 pose) x 2 + 930 same-Pokemon bonus = 4910. The TAS is 4890 (990 + 1000, x 2, + 910). Roundy's saved photo re-scores as 4860 (980 + 1000, x 2, + 900).
Scored by the game's own code. Taken in an emulator with controller inputs only, in one unbroken stretch from just after the start of Tunnel (progress 1.6) to the photo. Played twice with identical results. Not tried on a console or by a person.

## Files
- dugtrio_4910_shot.jpg: the screen on the frame the photo is taken
- dugtrio_4910_run.mp4: the run from just before the first Diglett photo (30 fps, no sound)
- dugtrio_4910_photodata.bin: the 0x3A0-byte photo record
- dugtrio_4910_inputs.json: inputs per drawn frame (1/30 s), counted from the save state tools/tn14.st. Hex: 0x1000 R, 0x20 Z, 0x80 A, 0x40 B, 0x100 C-right, 0x200 C-left; stick X is bits 16-23, Y is bits 24-31 (signed)

## Setup numbers for the photo
- Camera: x 811.967, y 480.424, z 1742.856 (block 4 coordinates; the cart is about 0.908 through the block, left/right value about 0.10)
- Aim: yaw 2.27525, pitch -0.00666 (radians)
- Animation: "look around", time 5.85, which is the 5th drawn frame of it (about 0.15 s in)
- Front Dugtrio 766 clear / 777 total px, second 367 / 404, third 191 / 193
- Pikachu must be out of the way: hit it with a pester ball at its second spot just before Diglett 3 pops up. It then misses its cue and never moves again.
- While zoomed, the cart's turning drags the aim. Holding the stick right at 14 (of 80) cancels it, so the aim stays still.

## How tight it is
- One pixel decides 4900 or 4910. In 211 tries with tiny input changes around this spot: 1 at 4910, 18 at 4900, 51 at 4890.
- 4900 came up from several separate spots and is less tight.
- Nothing above 4910 in roughly 90,000 photos scored by the game code (not a proof).

## Tools
tools/ has the scripts (they expect /tmp/w and the rig from snap-tools). fullb.py replays the run, loc2.py searches around it, latg.py scores every aim the stick can reach.

## Can a person do it? (added 2026-12-24)
Odds per photo, about 1,080 simulated photos per spot, scored by the game code. Assumes the correct frame, about 1 screen pixel of aim error (0.002 rad each way) and a small cart error (0.0005 forward, 0.003 left/right).

| Spot | 4860+ | 4880+ | 4890+ | 4900+ |
|---|---|---|---|---|
| Most forgiving (0.90825, 0.1013, yaw 2.2712, pitch -0.0069, animation 5.85) | 23.9% | 3.6% | 1.3% | 0.4% |
| Roundy's 4860 photo (0.9092, 0.105, yaw 2.2779, pitch -0.095, animation 7.15) | 3.3% | 0% | 0% | 0% |

The most forgiving spot aims about 5 degrees higher and shoots one animation frame sooner than Roundy's photo.
Played with real inputs and looser timing (button presses off by up to 2 drawn frames, photo off by up to 1): 100 tries, best 4860 (twice), none higher.
No spot tested gives 4900+ consistently. The error sizes are guesses, not measured from a person.
