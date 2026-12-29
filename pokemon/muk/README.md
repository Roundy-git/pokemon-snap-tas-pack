# Muk 4500 (Cave)
Beats fekete's WR (4170), Icy's TAS (4440) and our first version (4460). Confirmed on Oak's screen, real inputs from the course menu.

- `Muk4500.bk2`: BizHawk 2.10, Ares64, author Roundy, 19,779 inputs (101 s shorter than the 4460). `Muk4500.mp4`: the run with sound. `Muk4500_photo.jpg`: the photo.
- Score: size 990 + pose 1000, x2, + 520 for two other Muks.

## What changed from 4460
1. Grimer 2 takes its first ball at the wall while it faces sideways (841, 1388, yaw 1.62). Which way it faces is worth 50 to 70 points, and next to the wall most of its walks fail, so it stays there. `rd.py` (route), `hg2.py` (ball 1), `e4.py` (balls 2, 3).
2. Grimer 3 is brought to its spot with the planner while Muk 2 stands (`d7x.py`), hit while it faces the photo spot (`hs4.py`), all three are Muks at tick 15973 (before: about 21650).
3. `d8x.py` drives the cart to p 1.332 while all three hold. Photo at tick 16717, front Muk 12 to 20 frames into its idle, bottom of the cart's bob.
4. `dm.py` / `fb4.py`: aim search on a real photo record, then landing it. `full.py`, `oak2.py`, `mkfin2.py`: replay, Oak, movie.

## Ideas checked
- Ball-hit frames of the back Muks: at most +20 (`hitv.py`, the game's scorer on the 4460 photo). Lag throw spots that reach them in the throw model: p 1.27 to 1.318 (`spots.txt`, `snaphit.py`), not tried in the game.
- Fourth Grimer: visible from p 1.05 on, but only where the front Muk is cropped (`quad.py`, `g4v.py`). Search, not proof.
- Room left: size 990 to 1000 is +20.

New scripts are in `tools/v2/`, saves in `best/v2/`. They need the files in `tools/` too.

---
# First version
# Muk 4460 (Cave)
Beats fekete's WR (4170) and Icy's TAS (4440). Confirmed on Oak's screen, real inputs from the course menu.

- `Muk4460.bk2`: BizHawk 2.10, Ares64, author Roundy. 25,865 inputs. `Muk4460.mp4`: the run with sound. `Muk4460_photo.jpg`: the photo.
- Score: size 1000 + pose 1000, x2, + 460 for two other Muks (237 + 222).

## Idea
Three evolved Muks in one photo. Grimer 1 and 2 (block 0) and Grimer 3 (block 1, appears after photographing Grimer 1) each take 3 balls.
Grimer 3 is hit while it turns through the camera's direction, so it stays facing the camera as a Muk. That gives pose 1000 with no fourth ball.

## How it is steered
- The cart stands still during a C turn. Alternating C_Left / C_Right between directions 0 and 1 every 16 ticks leaves one moving tick per turn (about .000035 to .00005 of p per tick).
- R on the C press draws 4 random numbers per tick for 16 ticks, so R or no R on each turn chooses what the Grimers do next. Extra free R ticks cost track (.0018 p each).
- All Cave randomness that matters comes from Grimers 1 to 3, four Dittos and R.
- An aim starts to pan only after the reticle reaches the edge (about 20 steps).
- Photo at p = 1.361, tick 22258, bottom of the cart's bob (T = 180 mod 240).

## Tools (main ones)
c3.py controller, p5.py + fh.c planner, d3x.py checked search in the real game, hs.py hit timing for the facing pose, r3.py balls 2 and 3, ph4.py test photos, dm.py / fb3.py aim search and landing, full.py replay from boot, oak.py, mkfin.py, vid.sh. Emulator states in `best/` and `states/`.

## Room left
Simulated limit with three Muks is about 4600. The second Muk is 65 of 79 pixels visible. It would need to stand nearer x 780-812.

## More notes
- Grimer 3 appears only after photographing Grimer 1, and Grimer 4 after Grimer 2. Three hits evolve one. It keeps the place and direction of the first hit if the next balls land 47 to 115 steps apart, before it walks.
- Changing pose, frame, direction or place inside a real photo record is a quick and true test of any idea.
