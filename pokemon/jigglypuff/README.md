# Jigglypuff (Cave) TAS: 6590, 2026-12-29
**6590 = (1200 special + 340 size + 1400 pose) x2 + 710**, on Oak's screen with real inputs; the BK2 replays the photo identically. Icy's TAS 6570, WR 6550. Files: Jigglypuff6590.bk2 (author "Icy, Roundy"), .mp4, _photo.jpg, _oak.jpg.
## New over the 6580
An apple hit on a dancer on stage: it hops and does a hit animation (about 213 steps) while it keeps moving on its path, then its dance starts over at frame 0. The singer isn't disturbed. So one hit each sets which dance pose each dancer has at the photo.
- J3's last hit at T 3081, block 3 entry planned 3597, dancer hits at T 4682 and 4758, photo step T 4983 (singer 54.0, dancers 43.5 and 7.0), cart p .407, visible pixels 133, 163, 134.
- The hit pose itself is smaller than the dance (118 against 148 px).
- The throw doesn't connect when the cart is still too far back (block 4 p about .19 at the hit; about .21 works).
- After an off-centre view the cart runs faster; a pair of C turns holds it.
- Main one: biggest found 137 px, 143 needed for size 350.
- Best found with both dances free: 6590, never 6600 (search, not proof).
Tools: work/h5.py h8.py (combinations), k3c.py (ride), k7.py (dancer hits), j24.py sel6.py j25.py (aim, real photos), v1.py (simulator against the real photo), finj2.py. States x_4758_7, x_4756_6.5; PX0_*.p first entries are 6590.

# Earlier version: 6580
# Jigglypuff (Cave) TAS: 6580, 2026-12-29
**6580 = (1200 special + 340 size + 1400 pose) x2 + 700**, on Oak's screen with real inputs; the BK2 replays the photo identically. Icy's TAS 6570, WR 6550.
Files: Jigglypuff6580.bk2 (BizHawk 2.10, author "Icy, Roundy", because it starts from Icy's save state and uses the first 900 frames of Icy's inputs), Jigglypuff6580.mp4, _photo.jpg, _oak.jpg.

## How
All three on stage, singer in the middle (special 1200, pose 1400). Stalling a freed Jigglypuff decides on which step it starts dancing:
- Jigglypuff 2 is hit three times (T 1975, 2300, 2621; T = game step counter 0x80040CF4), Koffing 3 at 2873, Jigglypuff 3 once at 3079. A hit on a freed one costs about 314 steps, then it can be hit again.
- Last hit to first dance step: 1145 steps for Jigglypuff 2, 1167 for Jigglypuff 3 (from its spot).
- The singer's clock starts when the cart enters block 3 (planned 3600).
- Photo at T about 4979, block 4, cart p .405, yaw -1.376: singer anim 50.0, dancers 10.0 and 8.5. Visible pixels 133, 156, 134.

## Limits
- A photo back at the Koffings can't pass 6400 (no special there, best pose is the hit pose).
- Only three Jigglypuffs can exist at once.
- Search over about 4,500 recorded dance steps of each, any cart place and aim: best 6580, never 6590 (search, not proof). Some of those recorded poses were half an animation step off, so a rare 6590 could have been missed.

## Lessons
- RAM reads once per frame pair the position of one step with the animation time of another. Take exact poses from real photo records (work/j15.py), then the simulator is right to the pixel.
- Photos show every 2nd step; the camera is 0.2 step before the simulator's step (0.2 old + 0.8 new).
- Block entry happens on even steps, so the singer moves in whole animation units.

## Tools (work/, paths point at /srv/dt and /srv/jp)
jg.py jt.py jp.py (game wrapper, throws), j2 j3 j4 j4b (hits), j5.py E (block 3 entry), j11d.py (ride to the stage), j15.py (exact poses), j20.py (which timing opens 6580), j22.py (aim plans), j23.py (real photos and score), finj.py chkm.py vid.sh (BK2, check, video). st/ has the states; PQ0.p first entry is the 6580.
