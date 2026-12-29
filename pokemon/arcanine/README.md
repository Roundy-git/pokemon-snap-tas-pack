# Arcanine 6200 (Volcano), 2026-12-29
**6200 = (990 size + 1200 pose) x2 + 1820**, on Oak's screen, real inputs, BK2 photo replays identically. Beats Icy's TAS 5930. Author Icy, Roundy: Icy's own inputs up to frame 3803, new from there.
Files: Arcanine6200.bk2 / .mp4 / _photo.jpg / _oak.jpg. Work: work/ (tools.tgz has simulator and scripts, paths /srv/ga and /srv/arc).

Route after Icy's three pool pop-outs and first apples: Poke Flute, five apples with one camera turn, one Pester Ball (gas on the front one makes it shake its head), one last apple that makes the other two run in. Photo 44 steps after the last throw, road m 0.533.

Simulator: ds.c (crowd, Arcanine numbers), an.c (search), judge.py (picture, game's own scorer on simulated worlds).
Order: fitrx.py (crosshair of a start state) -> srch4.py SECS STATES (search, penalty for camera turns) -> live2.py STATE PLAN K OUT BACK (ride and compare) -> aimA.py -> phA.py (real photos) -> aimT2.py / phB.py (fine aim) -> finA.py, chkA.py, vid.sh.

Lessons: photo steps are only every 2nd step (even z.c.t in these rides, odd in Icy's); searching the wrong ones cost 60 points. Wrong start crosshair cost 70 units.
Ceiling: searches level off at 6200 from Icy's frame 3804; earlier starts (3528 to 3723) gave 6060 in 15 minutes; freely placed about 6325; formula 6400.

## More notes
- Icy's setup: three out of the pools, about 10 apples to a triangle, the Poke Flute (C down) holds all three facing the cart for about 460 steps while it drives up, gas on the front one, last apple makes the other two run in.
- Against Growlithe: they push apart to 294, stop 250 from an apple, the head shake lasts 79 steps. They dance while the flute plays (not while eating), and any throw stops the flute. The jump out of the pool is worth 1000, the shake 1200.
- Placed by hand: triangle about 6100, one jumping out of a pool behind the others about 6070, two jumping about 5680.
- A state taken from a recording can have the wrong crosshair column, which does not show in the view. It moved throws by 70 units. Push the stick sideways until the view turns to test it (`fitrx.py`).
- After the last apple there are only 44 steps to aim, so use all of them.
- Keep one plan per layout in the search pool, or it fills with copies of one plan.
