# Metapod (River, block 3): 4880 TAS, 2026-12-29
Result: 4880 = (930 + 1000) x2 + 1020 on Oak's screen. Metapod4880.bk2 (author Roundy, own inputs), .mp4 (sound), _photo.jpg, _oak.jpg. Photo bytes identical on playback from power-on.
Ride: Pester Ball drops M1, M3, M2 and M4, two C-right turns back, 5th ball's line makes M2 jump, zoom, photo 142 steps after M4's drop (M2 38 steps into its jump).
Room left: 0 to 20 in this layout. The 4900 below had the low ones at height 0; in the game they hang at 2.12 and the best found is 4880 (search, not proof).
Rebuild: tools/plan.py (exact ride + Metapod heights), full2.py (three drops), jo.py / jp.py (whole ride), jq.py (game scorer in the loop), shot.py (ride it in the game), finm.py (BK2), chkm.py (playback check), vidm.sh (video). States in states/.
Corrections: low idle animation = half the step count mod 38.5 (not 40). The simulator loses parts of thin threads on M1 and M2: score finals with score.py.

## Strategy search before the ride
To beat: 4840 TAS (Icy) = (920 + 1000) x2 + 1000. Decomp: src/river/6C6A70.c.
4 Metapods, fixed x/z in block units: M1 (-490.75,-82.24) yaw 1.75, M2 (-112.43,-440.31) 1.642, M3 (-310.75,310.03) .156, M4 (-246.02,521.02) -.068. Never pushed or moved sideways.
Heights: hang at 444.65 (M4 436.52). Pester Ball direct hit on a hanging one: falls 2.97 a step to 2.12 (about 149 steps). A low or falling one jumps back up at 9.9 a step (no reaction while rising) when a thrown item's flight line passes through it at any distance (code: commands 8 ball / 12 apple). Moving animation = half the step count, mod 40.
Full pose 1000: facing 0-15 or 90-105 degrees from the camera.
Best simulated (game scorer): 4900, sim/GC.p. Eye (-237,89,719), progress .8513, side .82, pitch 6.3; M1 low, M2 37 steps into a jump from low, M3 low, M4 142 steps after its drop. M2 27 steps after a drop instead: 4890. All three low, coarse tuning: 4820 (the real TAS has 4840).
M3 as main: 4570 at best. M2 as main 4350, M1 as main 4000 on the road (simulator). Camera anywhere at normal height, off the road too: same spot wins, 4880.
tools/: copy into the snapsim folder. pre.py (road, poses, scenery), sa.py (free search), pol.py (reachable heights only), gc.py (climb with game scorer), real.py, draw.py (picture).

## More notes
- Final tuning needs the game's own scorer in the loop (`tools/jq.py`, 130 photos in about 7 s). The simulator alone stopped at 4860.
