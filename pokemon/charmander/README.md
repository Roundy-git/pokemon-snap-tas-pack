# Charmander (Volcano): 6780, 2026-12-29
**6780 = (950 + 1200) x2 + 2480**, on Oak's screen from the menu. All 6 Charmanders at a spot a little earlier on the ledge (cart about 4.76 to 4.80). Read edge2/README.md for the chain, method and tools. Pictures: oak_photo_6780.jpg, oak_score_6780.jpg.
- Room left: the search levels off at 6844 simulated, and real photos come out 40 to 70 lower. This is the best part of the edge found (search, not proof). Layouts with the cart parked at the egg were not tried.
- Throw each apple many times for real with exact aim, and plan again after each.
- A turning Charmander finishes turning to its old target before it looks again. With that in the simulator the crowd matched within 0.3 units.
- One jumping right on top of its apple turns unpredictably, so rate a throw from the real state 27 steps after it.
- Apples on the ground hide other Charmanders (about 40 points).
- Idle ones within 333 of the camera stop, turn to it and roar over and over.

---
# Earlier version
# Charmander (Volcano), new spot further up the course (section 4, p 4.82)
BEST: 6710 = (910 + 1200) x2 + 2490, on Oak's screen from the menu (2026-12-26). Charmander6710.bk2, new/fullF.p (inputs), new/oakh.p (menus), mk6710.py. Chain: H_5 -> K1412_6 (run7) -> N84_7_6663 (lot9) -> sw_N84_7_6663_931.p row 0 (sh4).
Before that: 6650 (Charmander6650.bk2) and 6660 (Charmander6660.bk2), group N38_7_6675 from G10a_6.
From 6650 to 6710:
- pipe2.py passed NEED in the place of K, so lot9 steered to the worst plan. pipe3.py is the fixed loop: pipe3.py LANE MINS NEED, with NEED 6525 so many more throws are really thrown.
- A rating after the throw is luck, about +-100: a cart position off by 0.001 changes it by up to 200. Planned from the exact position after the camera swing (hbase.py, hopt.py) groups give about 6500-6540, so good groups come from many real throws, rated in the game.
- Photo: sh4.py STATE YAW PIT T+1 SECS SEED 12 (T = best step of the in-game rating). Several rounds of random zoom aims, each closer around the best one. 6663 in-game rating became 6710.
- sh3.py with a zoom aim off by .02 rated the 6650 group only 6410, so do not judge a group on one sweep.
What got it from 6590 to 6650:
- After the last throw the camera swings to the photo and the cart slows 12-17%; the simulator (ann.c, setph) now includes that. Without it the camera was 14 units off.
- lot9.py TAG I OUT SECS SEED NEED: last throw on the cursor's pixel grid, rates every release moment, then rates the thrown group in the game itself. Real shots land about 25 to 60 below that in-game rating.
- Photos land only on every second step. sh3.py's last argument is a pause length (31 = other parity); it did not help here.
- The jumping Charmander stands nearly on its apple, so its facing is luck (about 100 points either way).
- sh4.py: fine grid of zoom aims. pipe2.py LANE MINS NEED: automatic loop.

Older notes (6590 version):
6590 = (890 + 1200) x2 + 2410, shown on Oak's screen when the run is played from the menu (2026-12-26). Old best TAS 6570 (stuck on the apple).
- Charmander6590.bk2 / .mp4: the result. new/fullB.p = full input log, new/oake.p = menus and Oak, tools/search/mk6590.py writes the BK2, vidC.sh renders the video (needs ffmpeg copied to BizHawk's app/dll).
- Chain of states (all with inputs): kick.State -> s2 -> A_2 -> F_3 -> H_4 -> H_5 -> S0_6 -> W2_7_6628 (new/). Photo sweep: sh2.py.
- tools/search/ann.c: crowd + cart simulator, matches the game to about 15 points when the throw is known exactly. Order inside a step: apples move first, then Charmanders; hits and landings act after the Charmanders have moved.
- rr.py STATE SEED OUT MINS seeds: search. run7.py: real throw + re-plan. lot6.py TAG I OUT SECS SEED: last throw, homes in on a small target window. photo.py/ph2.py: finds the photo moment. sh2.py: fires the shutter for real at many moments and aims.
- Throw rules: the apple leaves at (step counter after the press frame) - 1, with the aim one frame further on. Letting go of the stick lets the view spring back up ~0.08, so low throws must be released while holding down.
- Stick 7 does very little but adds up: do not zero it afterwards.
- Best tuned value of the photo moment is 6650, real shots reached 6590.

## More notes
- Six can be used, in section 4. Numbers 1 (-6400, 2389) and 2 (-7267, 1150) are free, and each calls 2 friends the first time it reaches an apple.
- The cart waits at the Moltres egg (4.40) as long as you like. An apple on the egg frees it. All six are deleted at 5.15.
- The new spot is 4.72 to 4.90, ground tip at about (-7640, 780), 220 units from the track. It was Roundy's idea.
- The main one must be jumping at an apple (pose 1200, 100 steps per loop). The others can be in any pose. They push apart to 108 units.
- After reaching an apple they first turn to face it (0.1 rad a step), then jump.
- Good groups are luck: make many real last throws, rate each one in the game, then take closer and closer photo rounds.
