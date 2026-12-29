# Staryu (Valley) 4620, 2026-12-27
Beats the WR 4350 (590 size, 1000 pose, x2, +1170). 4620 = (870 size + 1000 pose) x2 + 880, on Oak's screen with real inputs. No Staryu TAS was known before.
- `Staryu4620.bk2`: BizHawk 2.10, Ares64, 9055 inputs, author Roundy, photo at input 6488. Replaying the inputs from the start gives a byte-identical photo (checked with 0 and 1 extra start frames).
- `Staryu4620.mp4`: video with sound. `Staryu4620_photo.jpg`: the glitch step. `Staryu4620_oak.jpg`: Oak's score.

## Strategy
Circling Staryus always stay exactly 500 units from the cart, so the WR style tops out near 4430 (search, not proof). A Staryu that is still chasing the cart can look much closer:
1. Three Staryus. A photo with a red dot wakes a hovering one from up to 3600 units away. It then flies at the cart (19.8 units a step) and always faces it, so its pose is 1000.
2. Staryu 3 is woken in block 4 (tick 5752) and chases the cart from behind for about 390 steps, still 500+ units away.
3. Staryus 2 and 1 are woken later (steps 94 and 314 of the plan) and circle at 500.
4. At a few exact track positions the cart position glitches for one step and jumps back along the track (here 5.08137, about 208 units with this sideways position). A on that step photographs Staryu 3 from about 307 units, with the other two circling behind it.
5. The exact track position (window about 2e-7) is reached by choosing when R (dash) is held: `final5.py`, `cs.c`.

## Mechanics
- Cart, Staryu positions, heights and spin are simulated exactly (`cs.c`, `final2b.py`). Circling Staryu: height = ground at its last position - 50, phase falls 4 degrees a step, it spins at its own fixed rate, turns at most .1 rad a step toward the cart while chasing.
- Staryu 1 is hidden by the gorge wall until track position 4.968. Staryu 2 leaves about 290 steps after the save. The camera can not tilt above .787.
- One lag step at the block 4 to 5 change.
- Glitch spots: `lim4.py` lists all of them. All top out around 4550 to 4660 (random search with the true heights, not proof).

## Limits
Real photos: 4160, 4360, 4450, 4540, 4610, 4620. Best aim found around the last photo in the game's scorer: 4620.

## Files
tools/: `final5.py` (plans), `pol.py` / `fine.py` (launch times), `rs.py` (score a planned picture in the game's scorer), `exec2.py` / `exr.py` (run a plan in the game), `vw.py` (re-aim a real photo), `root.py`, `fin.py`, `oa2-4.py` (movie), `chk.py` (replay check), `vidS.sh`. best/: savestates, plan and inputs. Scripts expect /srv/st and /srv/bz.

## More notes
- Photos with the red dot work from 3600 units here, but terrain can block them.
- Pressing A one step after the wanted step records that step.
