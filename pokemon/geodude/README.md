# Geodude (Valley) 4,470
WR 4,450, TAS 4,460. This run: size 1000, pose 1000, x2, same Pokemon +470. BizHawk 2.10, Ares64, scripted controller inputs only. Not tried on console, by a person, or with added lag.

- `Geodude4470.bk2` (author Roundy, starts from the savestate in NewSnorlax4060.bk2), `geodude_4470_bizhawk.mp4`, `oak_4470.png`, `tools/`.

## Inputs (frames of the file, 60 per second)
| Frame | Input |
|---|---|
| 3966, 4074 | C-right, C-right (to the right side of the river, then ride looking back) |
| 4094, 4110 | C-left, C-left (forward again) |
| 4282 | C-left (look at the wall) |
| 4330 | B: ball at the right Geodude |
| 4348, 4366 | C-left, C-right (only there to stop the cart drifting left) |
| 4432 | B: ball at the left Geodude |
| 4446 | hold Z, small aim push |
| 4516 | A: photo |

## Why it works
- Hit Geodudes always do the same thing: jump off, land, idle, run back. No luck involved.
- The right one is the main subject, photographed 147/60 s after its hit, as it turns toward you. The left one is caught landing, 37/60 s after its hit. So the hits are 1.83 s apart.
- Size and pose are maxed at 4,000. Only the second Geodude can add more: 258 visible pixels give +470. 4,460 needs 248 or more.
- Zooming 2 frames earlier or later shifts the cart by about 1.5 units, which was used to find a spot with a 4,470 aim.

## Limits
- Search over cart spots and timings with a fast copy of the scorer, best ones checked with the real scoring code: nothing above 4,470. Not a proof. A third Geodude can't be in the frame from this spot.
- Slack in simulation (nothing tried by a person): the photo must be on one exact drawn frame (1/30 s) for 4,450+. The hit gap can be about 0 to 4 sixtieths short, not much else. Cart spot along the river is loose, about a quarter second. 4,470 itself needs an aim a few hundredths of a degree wide: TAS only.
- Shorter route (tools/h2.py): C-right three times, ball, C-left, C-right, ball, Z, photo. Played in BizHawk, it reached a spot and timing where the best possible aim scores 4,450 in the real scoring code. That photo itself was not taken.
