# Ditto (Cave) TAS: 6230, 2026-12-29
**6230 = (1000 size + 1150 pose) x2 + 1930**, on Oak's screen with real inputs, BK2 photo replays identically. Replaces our 6160; WR 5910 (Roundy). Files: Ditto6230.bk2 / .mp4 / _photo.jpg / _oak.jpg.
Roundy's ideas made it: choose where the Bulbasaurs wander (random numbers), more C stalls. Start sp3_9586: they stand close together, 3 Pester Balls, 3 apples, photo at block 1 p 0.52.
## Room left
Freely placed near this spot 6250 to 6270 (quick search), limit 6300. Other starts have plans of 6207 (sp13_12113) and 6203 (sp3_9605) on the measure where the 6230 ride was planned at 6213; not ridden to the end.
## Tools (ride2/, paths point at /srv/dt)
spn.py records real starts with random dashes and view turns, respn.py re-reads them, s8.py first look, s7.py new apple plans, s6.py polish with pictures, s9.py polish one start, r4.py ride (last number: steps before the photo, negative = stop at that step and save a new start), dv.py simulator beside the game step by step, bv.py value of the real state, a2.py + ph2.py aim and photo, fin.py chkm.py vid.sh.
Simulator facts found: loop count of a walking Bulbasaur must be read (+0x14), a Bulbasaur turning into a Ditto still blocks items for 76 steps (radius 90), random walks turn +30, -30 or 180 degrees. If all eat times read one step ahead of the simulator, it is only the moment of reading: aim with the simulator's times.

---
# Earlier version
# Ditto (Cave) TAS: 6160, 2026-12-29
**6160 = (990 size + 1150 pose) x2 + 1880**, on Oak's screen with real inputs. Beats Roundy's WR 5910 (youtu.be dt_jYJE6Uc0). No other TAS known.
Files: Ditto6160.bk2 (BizHawk 2.10, author Roundy), Ditto6160.mp4, Ditto6160_photo.jpg, Ditto6160_oak.jpg. The photo replays identically from the start.

## How
3 Pester Balls (thrown around the seam of block 0 and 1) turn the three Bulbasaurs into Dittos, 5 apples bring them together eating in step, view turns hold the cart while they walk, photo at block 1 p about 0.60 when all three are stretched tall (eat times 63.2, 62.2, 61.8).

## Room left
Limit with three Dittos 6300. Freely placed 6260. Best simulated rides from this layout 6160 to 6170, a mirrored layout (4 apples, opening c03) 6120. So about 10 to 100 points, only with a new layout.

## Tools (ride/, paths point at /srv/dt)
b.py g.py ds.py (game wrapper, state reading), ds.c (exact simulator: cart, items, Bulbasaurs, Dittos with moving collision centres), an.c + sr.py (annealing), a1.py (3 ball openings), s2.py (apple plans by quick guess), s3.py (polish by the picture), r3.py (ride a plan, sync the end state), a2.py + aim.py (aim), ph2.py (photos, real score), fin.py chkm.py vid.sh (BK2, playback check, video). best/ holds the winning plan (06170_c00_422152.p), states u1*, photos PH_u1.p (first entry is the 6160). mk.sh builds.
Lessons: the photo shows the Pokemon of step k with the camera of step k-1; only odd steps are drawn here; after a lagged view turn copy the tracked cart (g.z) into the simulator state, the speed field differs; collision centres move with the animation, which decides how they push.

# Simulated plan made before the ride
Target: Roundy's WR 5910 = (990 size + 1150 pose) x2 + 1630 (youtu.be dt_jYJE6Uc0; exact record in snap-tools/roundy_save.fla at 0xc1a0). No TAS known.

## Idea
All three Dittos eat in step and are photographed at eat time about 62-63 (anim 7, 0.6 per step, loop 85 = 141.7 steps), when they stretch tall. Side by side, about 450 units from the cart, block 1 p about 0.545, cart height about 1290.
- Limit with three Dittos: 6300 (4300 main + 2 x 1000). Freely placed: 6260 in the game's scorer.
- Best route: 6180 in the game's scorer. 3 apples landing at steps 60, 191, 330 at (-799,922), (-916,712), (-938,841) (block 1), photo at step 472. Step 0 = all three are Dittos at their spawn places. Others: 6150, 6140. data/final_routes.p has routes, camera and records.

## Mechanics (decomp + RAM)
- Only eating has a special pose (1150), at any angle. Everything else is 1000 at best.
- A ball turns a Bulbasaur into one Ditto (one each). 4 exist: three in block 1 at (-1177,589) (-884,1004) (-285,1171); the 4th in block 0 at (-2531,-2910) in block 1 coordinates, on ground cut off from the others. It would also be too far off / out of frame as background.
- Dittos ignore new apples while eating; before that each new apple within 600 redirects them. Run 80 (2.64 per step), stop within 50, pushed apart to 119.6.
- Being 2 units off in eat time (3 steps) costs about 100-250 points.

## Assumed, NOT checked in the game
Dittos still at their spawn places, apples already at rest where they land, apple life 337 steps, no random walk before the first apple, cart dashes with R from p about 0.29 to 0.54 after the last throw. Reachable throw spots come from straight ahead views only (reach.py).

## Tools (paths point at /srv/sim, copy snapsim to /srv/sim/s first)
an.py free placement, dm.c + lu.py crowd and apples (gcc -O2 -w -shared -fPIC -I s -o dm.so dm.c -lm), cold.py + hc.py tuning, pic.py pictures.
