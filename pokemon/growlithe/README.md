# Growlithe (Volcano): simulated plan, 2026-12-29. No TAS yet. Roundy is riding a newer version of this plan (first ride 6120, new plan 6230 simulated), so ask before starting.
Target: WR 6120 = (1000 size + 1300 pose) x2 + 1520 (youtu.be hhI3pJSF4ls), three side by side, all shaking heads after one Pester Ball. No TAS known.

## Best plan: 6200 in the game's scorer (full simulated sequence)
Four apples gather all three near the edge, then one Pester Ball bursts so that TWO shake their heads (one is the main) while the THIRD is still eating.
- Block 5 local coordinates. Step 0 = all three idle near where they leave the pools. Apples at rest: 101 (-188,-1122), 319 (-534,-1492), 571 (-342,-1016), 731 (-178,-636). Ball thrown at 1041, bursts at 1061 at (-169,-735). Photo at 1104, road m 0.366, lateral 0.75.
- Pixels: main 768, second 761, eater 412. The eater is the weak part: more of it = more score.
- Exact plans: sim/dyn2.p (kind, score, (plan, Growlithes)).
## Limits found (searches, not proofs)
- Formula: 6600. Freely placed at the real spacing: 6330 in the game's scorer. Rules kept but walking not checked: 6310. With walking: 6265. With the ball's real flight: 6200.
- All three shaking (WR idea): about 6210 with rules, about 6160 with the real ball flight. Main shaking with both others eating: not above 5970 once walking was simulated.
- Closer than 163 apart would give 6390 (140) to 6500 (120), no way found.
## Mechanics (decomp)
- Only shaking heads has a special pose (1300, any angle). Shaking = ball gas within 150 WITHOUT a direct hit. Lasts 129 steps, 0.7 per step, they turn to face the ball (0.1 rad per step). A shaking one ignores apples and gas; a direct hit knocks it into the hit animation.
- 3 pools, each gives at most one Pokemon: 20% Arcanine, 50% Growlithe, 30% nothing (try again). So 3 is the maximum. Ball must land in lava within 200 of the pool. Pools at (-1030,-685) (-567,-2082) (-1103,-1348).
- Push spacing 162.8, hit ball radius 81.4 with its centre 57.7 above the feet. Run 5.28 per step, stop 100 from the apple. Eating 0.5 per step, loop 240 steps, tallest at times 48 and 84-96. Every apple landing within 600 calls all that are not shaking.
- They stand on a flat plateau (height 300), x below about -150, camera about 95 higher.
- WR throws the ball by looking down zoomed, letting go of Z for an instant, throwing, zooming again. About 70 steps before the photo.
## NOT checked in the game
Pool luck and exact standing places after the jump, random walking before the first apple, whether the four apples can be thrown in time from the moving cart (spots are 350 to 1100 from the road), apple rolling, smoke at 43 steps after the burst, apples hiding legs. Cart speed between ball and photo is an average. Pose times are rounded to 2-7 frames.
## Tools (sim/, paths point at /srv/g and /srv/sim/s)
base.py, fetch.py (poses), ann.py/ref.py (free placement), con.py/con1.py (rules), cr.c (crowd), dyn.py (walking), dyn2.py (plus ball flight), ver*.py (game scorer), pic.py.
