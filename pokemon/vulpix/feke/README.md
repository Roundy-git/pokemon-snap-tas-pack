# Trying Feke's type of setup (2026-12-28), result: nothing above 5730

Idea: one Vulpix knocked over in front, two behind. Freely placed 5860 to 5900 (game's own scorer), but not reached by any ride.
- Best complete rides (4 apples + 1 Pester Ball, photo q about 3.18-3.20, start state S2 = L2_s2) with the camera turn counted, exact simulator: 5730 once, most types 5690 to 5720.
- Real game: best photo 5170. From the real state after throw 6 the plan was worth about 5700.
- Scores of 5740 to 5750 in older logs do not count: no time for the camera turn, or the fast simulator copy.

## Order of the tools
f/vk.py (apples only, last knock over assumed) -> f/hit.py (real Pester Ball) -> f3/fam.py or f3/ct.py (tuning with the real camera turn, exact simulator) -> pre.py + f3/live.py (ride throw by throw) -> f3/branch.py (many variants of one throw in the game itself). auto2.sh runs the search part by itself.

## Lessons
- f = fast simulator copy (liban2), f3 = exact one (liban3). These rides are so sensitive that only f3 can be trusted for the final plan.
- Pressing Z centres the view on the crosshair, which still sits where the last throw was aimed. The turn is about 0.025 rad per step, so 30 to 36 steps are needed after the last throw.
- Memory is sometimes read in the middle of a game step (before the push, one Vulpix one step behind). Never copy Vulpix positions back into the simulator; only item flights.
- An apple bounce off a Vulpix is the point where plans break: try that throw in the game in many variants.
