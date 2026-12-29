# Snap throws (the "lag" apple glitch) on demand

What it is: at a few exact track positions the game puts the cart in the wrong place for one step and back the next. The apple gets 50 (aim) + the cart's movement in that step, so a throw right after the wrong step flies far (78 to 126 speed seen with real inputs, normal ~53). Thrown on the wrong step itself it gets the opposite push. It is not caused by lag.

Consistent? For a TAS, yes: the cart model here matched BizHawk exactly on River and Volcano, and in the final tests every throw sent to BizHawk hit its spot (River 6 of 6 and the 6-throw chain of the 4,540 Slowpoke; Volcano section 2, 11 of 11 in two rounds after adding the section speed factor). A few early River throws got no push because the cart had drifted fully to the wrong side: watch "side".
Landing: River 2 to 24 units after a few corrections. Volcano was only tried for a minute per throw on hilly ground: best 127 units off, so aiming there still needs work. Not for people: a spot is about 1/300 of a step wide. Only apples were tested. Console untested.

## Steps
1. Save a BizHawk state in the course, before the spot, with its input log: `X.State` in SNAP_W and `X.sl` here (pickled list of (buttons,x,y)).
2. `python3 dumpram.py /path/X.State volcano` writes the course memory the other scripts read (once per course).
3. `COURSE=volcano BLK=1 python3 spots_table.py` lists spots as position:line:level. BLK = track section, from 0. Level 1 = biggest jump, but the jump's direction decides if it is useful. "side" = cart sideways position (0 = line 1, 1 = line 2). It changes how much of the jump you get.
4. `COURSE=volcano BLK=1 MLO=.3 MHI=.55 python3 throw.py t1 X .4412:1:3 Tx Tz Tmin out 20 60`. It rides up, stalls with C-left/C-right until tick Tmin, finds stick inputs that put the cart exactly on the spot with the right view, throws, and corrects from the miss. ~70 s. Run 3-4 with different tags or DW/SIDE at once.
5. `python3 mk.py X out Y` saves the state after the throw as Y, ready for the next one.

## Tips
- Leave 60+ steps before the spot. Under ~45 there are often no solutions. "noaim" = that spot can't reach the target from there: change spot, target or sideways position. "no script" = more run-up, or other DW/SIDE.
- Facing right moves the cart toward line 2, facing left toward line 1 (.005 per step). END=C_Left throws while facing left.
- The item cooldown is 45 steps. A C press stops the cart ~15 steps.
- Sections have a speed factor (River 1, Volcano section 2: 2.63). It is read from memory.
- Slowpoke: reacts to an apple within ~585 units, stops ~70 short, waits until the apple is gone (~335 steps). Throws 220-250 steps apart led it 2,700 units up the hill.

Needs: biz.py from the BizHawk setup (SNAP_BZ), gcc, numpy. Settings are in conf.py. Example of a whole run: slowpoke/tools/snap/ and Slowpoke4540.bk2.
Files: path.c = the game's path code, snapsim.c = exact cart simulator and input search, sprall.py = spot finder, gm.py = ground heights.
