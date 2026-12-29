# Grimer 4370 (Cave), done 2026-12-26

**Result: 4370 on Oak's screen with real inputs** (size 970, pose 1000, x2, same Pokemon +430). Old record 4300 (one Grimer, 1000 + 1150).
- `Grimer4370.bk2` (BizHawk 2.10, author Roundy), `Grimer4370.mp4`, `Grimer4370_oak.jpg`.
- Photo: Grimer 3 stretched up while it evolves (27 of 36 animation frames in), facing the camera, Grimers 1 and 2 behind it, never hit.
- Seeds and states: `best/` (t9_w3 = the moment before the final aim, g1_fb.p entry 0 = the aim, GR.p = all inputs + photo).

## How it was built
1. ph0: photograph Grimer 1 so Grimer 3 appears.
2. `sim/rt.py`: every walk of Grimer 3 has 3 fixed paths, so all reachable spots form a tree. It lists routes that end in a walk facing the camera at a good spot. Used route (1,2,1,1,1) from (-176,2977,5.83), hit at (-225,2942,6.00).
3. `sim/r6.py` / `r1.py`: walk the route in the real game. At each decision retry turns until the random numbers pick the wanted path. `l3.py`: ball 1 during the last walk, late start so little track is used.
4. `h3.py`: balls 2 and 3. A hit within about 46 ticks of the last one does not count (use a gap of 50+). Evolving starts about 45 ticks after ball 3, photo 101 to 110 ticks after ball 3.
5. `s4.py`: stall turns after ball 3 plus test photos, `ra.py` / `rb.py` / `fd.py`: re-aim them with the game's scorer, `fb4.py`: land the aim.
- The cart bobs up and down (camera height 975 to 1090, about 240 ticks per cycle). The photo must fall at the bottom (tick 16255 +- 240n), worth 100 to 150 points.
- Best positions here: cart p 1.335 to 1.353, Grimer 1 (1218,-162), Grimer 2 (1051,1252).

## Room left
Size 970 to 1000 is +60, same-Pokemon bonus up to about 450. The fine aim search tops out at 4380 for this setup.

---
# Earlier feasibility notes

# Grimer (Cave): feasibility, 2026-12-26 (no TAS made yet)
Target: 4300 WR (tied, https://www.youtube.com/watch?v=B-odoiEusUU): size 1000 + pose 1150, x2. No Grimer TAS found.

## Plan that beats it (~4440)
Photo of Grimer 3 while it swells up to evolve, facing the camera, with Grimers 1 and 2 (never hit) behind it.
Size 1000 + pose 1000, x2, + about 440 for the two others. Best simulated 4470, best confirmed by the game's scorer 4440.
- Evolve animation (index 4, 36 frames, 0.5/tick = 72 ticks, starts about 40 ticks after the 3rd hit). Photo at animation time 27-31, a window of about 8 ticks. Species is still Grimer (seen in real in-game photos up to time 34.5).
- It has no pose id, so it must face the camera within 15 deg for 1000.
- Any ball hit is pose 1150 from any side, but the hit Grimer is short. The cart then has to be so close that the others leave the top of the frame: about 4120 at most. With Grimer 4: 4320 at most.
- Cart p 1.33-1.36 (same place as the Muk 4460 photo), bottom of the bob.
- Spots: Grimer 3 near (-120..-250, 2890..2920); Grimer 1 near (740..1100, -700..0); Grimer 2 near (740..950, 1300..1500). Most spots in these ranges score 4330-4430.
- Head start: muk/states/i2_end.State (T 11926, p .667) has Grimer 1 at (870,-231) and Grimer 2 at (865,1350), both unhit. Next: photograph Grimer 1 so Grimer 3 appears, keep 1 and 2 near, lead 3, then 3 balls at Grimer 3 only.
- Only Grimer 3 ever gets close enough to be the main one.

## Tools (sim/)
Copy muk/tools and sim/ to /tmp/m. hvg.py makes the Grimer models with the rig, reach3.py the walkable areas, gms.c/gx*.c the fast scorer, g6.py/g7.py the search, g9.py/g10.py spot tables, ver.py scores with the game's scorer, r2.py draws a photo.
Fast scorer reads up to ~50 high, always confirm with ver.py.
