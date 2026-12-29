# Meowth 4520 in BizHawk 2.10 (Ares64), 2026-12-24

- Meowth4520.bk2: 4,926 inputs from the savestate in NewSnorlax4060.bk2 (Beach selected in the menu). Photo on input 2054. Camera Check and Prof. Oak both show 4520 = (1000 + 1200) x 2 + 120. Background Meowth 15 clear of 27.
- Meowth4520-run.mp4: the BK2 played from the start, with sound, through Oak's scoring.
- Author: Roundy. The rerecord count is still the one from the Snorlax file.

Route: R held through the course, pester ball 1377, let go of R 1510, C-right/C-left 1651/1684 and 1714/1744, apple 1817, C-right/C-left 1839/1873, stick turn 1906-1980, flute 1992, zoom 2001, small aim push 2025-2040, photo 2054.
Stick peaks at 75 and ramps up and down. No turn goes from rest to full in one step.

## How it was made (tools/)
- bridge.lua + bzemu.py: Python drives BizHawk live. t2.py rides to Meowth and saves states, bzfull.py plays the route closed loop, aims.py searches aims on the end states, s2 to s6 turn an aim into stick inputs, fin2.py writes the BK2, play.py replays and scores it, rec.sh records it.
- Zoomed aim moves in whole steps of 0.0003125 rad (sideways) and 0.0001875 rad (up/down). The 4520 pocket is smaller than one step. Three frames of stick just before zoom (16 or more) shift the steps by a fraction, so the pocket becomes reachable without moving the cart.

## Seed test (2026-12-24)
- The savestate's seed (RAM 0x80040F40) is 1, the value the game boots with.
- Same inputs, seed changed at frame 100 (before the course): 5 other seeds, none kept 4520. Three missed the ledge Meowth with the pester ball, so there was no shot (12345678, deadbeef, 00000007). Two scored 4380 and 4410 (89abcdef, 0000ffff). The cart was a few units to about 60 units off by frame 1300.
- Same inputs, seed changed at frame 1290 (just before Meowth): 4390 and 4350.
- Bot correcting as it goes, seeds deadbeef, 12345678, 0000ffff: 21 of 21 runs hit the ledge Meowth, and the front Meowth ran to the same spots and danced the same way as on seed 1.
- 4520 taken with real inputs on seed 0000ffff (15 of 27 clear). Simulated aim search reached 4510 on the other two.
