# Jynx (Cave) 4,490

Taken in BizHawk 2.10 (Ares64) with button inputs only, 2026-12-25. Oak: size 920, pose 1,200, x2, same Pokemon 250 = 4,490.
WR and TAS videos are both 4,450 (910, 1,200, x2, 230): W32iqxdzzzo and -Wt3YnZvhYY.

- `Jynx4490.bk2` (author Roundy), `jynx_4490_bizhawk.mp4`, `jynx_4490_photodata.bin` (photo record), `tools/`.

## Route (T = the game's logic counter 0x80040CF4, about 60 a second)
No R, no items, no stick before zooming.
1. Ride in. Flute at T6500 and T6560. C-left T6590, C-right T6750.
2. Third flute press at T6870, just as the near Jynx starts to wake. Only the third song gives the 1,200 pose. This starts the two dances about 1 s apart.
3. C-left at T7223 and again 16 ticks later: this looks straight back, almost exactly the needed view.
4. Hold Z from T7288, one slow downward stick push (150 frames, plus a slight sideways push), then A 196 frames after T7328.

## Why it scores more
- Size + pose cap is (1000+1200)x2 = 4,400. Everything above comes from the second Jynx, so the photo trades size against the far Jynx's visible pixels.
- The best cart spot is about the WR's own. The gain is the dance offset (near 113, far 52 of a 120-tick loop), the cart's bob, and the exact aim.
- C-left/C-right early on is only there to set the cart's timing against the bob and dance.

## Limits
- About 3,600 real-scored aims at this exact spot: 9 gave 4,490, none more. All cart spots and dance times were searched with a fast copy of the scorer, best ones re-scored with the real one: nothing above 4,490. That is not a proof.
- 4,490 needs yaw within about 0.002 degrees and pitch within about 0.01: TAS only. One stick unit down more gives 4,480 (4,470 one unit up).
- Simulated with random aim errors of ~0.11 degrees at the right moment: 45% are 4,450+, 8% 4,460+, 4% 4,470+. With ~0.29 degrees: 10%, 2%, 1% (110 photos each; unproven for people).
- C-left two or so ticks off still reached 4,450-4,460 in simulated photos; 6 or more late dropped to about 4,410 or less.
- Not tried by a person, on console, or with added lag.
