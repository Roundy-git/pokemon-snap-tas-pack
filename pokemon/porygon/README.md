# Porygon (River), 6,070 in BizHawk (previous best video 5,800)

- `Porygon6070.bk2`: BizHawk 2.10, Ares64 core, author Roundy. Real button inputs only, 7,849 inputs. It starts from the savestate inside the movie (the one from NewSnorlax4060.bk2), at the course menu.
- `porygon_6070_bizhawk.mp4`: the same movie, recorded in BizHawk, up to Oak's score.
- `oak_6070.png`: Oak's screen.
- `Porygon5910.bk2`, `porygon_5910_bizhawk.mp4`, `oak_5910.png`: the earlier version.

Score: (1,000 size + 1,400 pose) x 2 + 1,270 for the two other Porygon = 6,070. 5,800 is the most two Porygon can give, so only a third can beat it.

## What makes it possible
The Porygon with the pink patch (the one that opens the switch) normally wakes up in a cutscene. If a pester ball lands on it while the cart is still in the part of the course before it, it wakes up without the cutscene and walks around like the others.

## What changed from 5,910
The front Porygon is led in from the left, and the hilltop one stands where more of it shows. Fewer aims between throws keep the cart further back for the photo.

## Buttons
13 throws (4 pester balls, 9 apples), 1 photo, one long R hold, and about 95 C presses. Between throws the camera flips left and right to nearly stop the cart.

Throws, by input number (60 per second):
- Pester balls: 3021 (the long throw at the switch Porygon), 3240, 3290, 3721 (second hit on the front one while it eats, which gives the 1,400 pose)
- Apples: 3182, 3374, 3455, 3502, 3795, 3957, 4014, 4238, 4300
- Photo: 4545

## How tight it is
- Checked: the game's own scoring gives 6,070, Oak shows 6,070, and a replay from the start gives an identical photo.
- The photo can still beat 5,800 for roughly a tenth of a second (samples every 4 inputs: two in a row good, the ones on both sides mostly not).
- At the best moment, 5,810 or more is possible over about 0.09 radians left to right, but aiming slightly too high loses the centre (about 2,400).
- Simulated ceiling: about 6,150 with spots they can really stand on. Not reached.
- Not tried on console or by a person.

`tools/`: scripts, input logs and savestates used to find it.
