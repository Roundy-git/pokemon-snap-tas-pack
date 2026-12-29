# Kakuna 4,730 (Tunnel)
(930 size + 1000 pose) x 2 + 870 same-Pokemon = 4,730. Oak's own score screen shows it. WR 4,600 (Icy), TAS 4,610, Roundy's save 4,570.
Taken in BizHawk 2.10 (Ares64) with controller inputs only, played in one go from the menu. Not tried by a person or on console.

- `Kakuna4730.bk2`: the movie. `kakuna_4730_bizhawk.mp4`: its recording. `kakuna_4730_photodata.bin`: photo record (0x3a0 bytes).

## Why it beats 4,610
- WR and TAS shoot the Kakuna at (903, 961) while it falls, with 2 others in frame. This shoots the same Kakuna from nearly the same spot about 2 s later, just after all of them start climbing back up. That height lets a 4th Kakuna (1468, 505) into the left edge.
- Climbing is about 20 units per drawn frame, falling is about 60, so the moment moves about 3x slower.
- Counted: main 767 clear px, others 195, 118, 57.

## Timing (2 logic steps per drawn frame, 60 steps = 1 s)
- The rolling Electrode by itself makes all six Kakuna drop, at a fixed time after the course starts. Drop signal = logic counter 2244 in this run.
- They fall ~0.8 s, bounce, hang still, then climb. Photo at step 178 (3.0 s after the signal), about 0.2 s after the main one starts to climb.
- Cart: hold R from the start until ~0.2 s after the third stop ends (the one at progress 1.301), then no R at all. Look right until the cart is at its right limit, face forward, zoom at progress ~1.60, aim.
- Photo spot: block 1 at 0.681, left/right 1.0. Camera (704.7, 95.4, 957.3), yaw 1.7060, pitch 0.3776.

## Random part
Each Kakuna also bobs up and down on its own random timer until the signal. Best case: the 4th is at the bottom of its bob and the main one and the one behind it are at the top. About 7% of rides by my estimate. Any change to how long R is held reshuffles it (the dash uses random numbers). In the BK2 a short R gap during the third stop picks a good one.

## Odds (real scorer, error sizes are guesses)
| | 4,570+ | 4,600+ | 4,620+ | 4,700+ |
|---|---|---|---|---|
| right frame, ~1 px aim, good bobs | 42% | 30% | 22% | 1.3% |
| right frame, ~1 px aim, random bobs | 8% | 6% | 4% | 0.2% |
| ~2 px aim, frame off by ~1, random bobs | 1.3% | 0.8% | 0.5% | 0 |
Wait-until-they-hang-still photo (3 Kakuna, no timing needed): 4,580 at most in the search, so no record there.
Search: every Kakuna as the main one, every cart spot from progress 1.31 to 2.0. Placed by hand, 4,740 was the most the real scorer gave. Not a proof.

## Tools
tools/: ks.c + ks.py fast simulator (libks.so: gcc -O3 -march=native -ffast-math -shared -fPIC; needs rast2.c in emu/), others expect /tmp/w and the rig in snap-tools. tools/bizhawk/: ride.py, shoot.py (closed-loop ride), aimr.py (lands an exact aim), full.py (joins the run), mk.py (BK2).
