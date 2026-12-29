# Charmander 6780 (2026-12-29), new edge spot
6780 = (950 + 1200) x2 + 2480, on Oak's screen from the menu. BK2: ../Charmander6780.bk2 (mk6780.py). Replaces 6710.
Spot: cart about 4.76 to 4.80, a little earlier on the ledge than the 6710 spot. Main at local (-620,-250), 8 apples.

Chain (all states and inputs here): kick.State -> E_1 -> E_2 -> E_3 = A_3 -> A0_4 -> A0_5 -> A0_6 -> A0_7 -> Q3_8 -> photo s5_Q3_8_0.p row 0.
Full run: full/fullN.py (6710 run's first 4239 inputs + new inputs + ../new/oakh.p). full/fullN1.p = full input log.

Method (tools/): 
1. srch.sh TAG I MINS SEED: search from a real state (ann.c, env.sh sets the window and lowest aim).
2. ride.sh TAG I END SECS: climb7.py throws the next apple many times for real with exact aim, cont4.py replans the rest from each real result.
3. For aims below about -.25 use climb4.py/climb5.py (stick held down while throwing); climb7 can't reach them. PMX=.03 in env.sh keeps the search inside that limit.
4. sv7.py rates and saves the best last throws, sh5.py takes real photos and corrects its own aim, sh8.py tries many small changes around the best.

Fixed in the simulator (ann.c): a jumping or roaring Charmander finishes turning to its old target before it looks again; apples on the ground that hide others (pen.py). After that places match the game within 0.3 units and facing within 0.02 rad (vs.py).
Rating to real photo: about 40 to 70 lost (small aim steps while zoomed, apples, other step).

Room left: search levels off at 6844 simulated from the third apple. Freely placed Charmanders here: mostly 6700 to 7000 (not reachable for sure).
Egg layouts (cart parked): not tried, the edge gave an increase first. ann.c has parked mode, untested.
