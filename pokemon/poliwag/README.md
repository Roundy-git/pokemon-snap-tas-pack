# Poliwag (River) 5930, 2026-12-26
Beats TAS 5690 (Icy) and the 5600 video. 5930 = (970 + 1200) x2 + 1590, on Oak's screen. The BK2 replays the photo byte for byte.
- `Poliwag5930.bk2`: BizHawk 2.10, Ares64, 4955 inputs, author "Icy, Roundy" (inputs 0-1340 are Icy's, everything after is new). `Poliwag5930.mp4`: video with sound.

## Strategy
Photo very close to the group while they fall back down, so two are huge and two small.
1. First bank Poliwag launched by Icy's inputs. Pester smoke then launches #2 and #3 together, a second ball launches #1 about 210 steps later. This sets the jump rhythm of the three river jumpers.
2. C_Left view moves the cart sideways to lat 0.44, then ride. Jumper A is on its 3rd spot, B and C on their 4th.
3. One ball lands at step 1392 near (2525,-3647): the called Poliwag comes up with the 1200 pose.
4. Zoom at step 1484, photo at step 1534 (cart block 1, p ~0.418).

## Random numbers (predictable)
LCG seed at 0x80040F40, s = s*214013 + 2531011. Holding R uses 4 draws per step. On landing: draw 1 < 30% = called, the next pick is the pose (20% for 1200), then facing. So the number of R steps before landing (69 here from R1_44) picks the outcome. c7.py lists the good counts, c11.py throws with a chosen count.

## Limits
- The centre of the photo must be on the called one (1200). At lat 0.41 the other big one covers the centre and it drops to ~5500.
- This setup tops out near 5930-5950. Other simulated layouts reach 6230 and 6340 (Poliwag_simulated.jpg), but their jump timing was not reachable with the launch orders I tried.

## Files
states/ (savestates and input lists, J.p = everything after frame 1340), tools/ (c11.py throw, au.py aim, ra3.py real-scorer aim grid, fin.py final shots, mkf.py BK2, finish/ Oak and video), sim/ (S.py + sa.c, TIE=8 = this timing).

## More notes
- A jumper gives only the 1000 pose. The called one must be in the centre, and 20% of those do the 1200 pose.
- Three jumpers plus one called by a ball is the most that fit in a photo.
