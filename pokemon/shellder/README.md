# Shellder (River): 5360, 2026-12-28

5360 = (1000 size + 1000 pose) x2 + 1360 same Pokemon, on Oak's screen with real inputs from power-on.
Beats WR 5320 = (980 + 1000) x2 + 1360 (https://www.youtube.com/watch?v=fMor9KrG-Bw). No TAS existed.

- Shellder5360.bk2: BizHawk 2.10, Ares64, author Roundy. Played back from power-on, the photo record is byte-identical to the scored one.
- Shellder5360.mp4: video with sound through Oak. Shellder5360_oak.jpg, Shellder5360_photo.jpg.

## Strategy
Three Shellders of the first group (S3 in front, S1 and S2 with it). R is let go for a moment at two places so that the shells' opening animation and the cart's bob both fit the photo, then R is held through the current while the view stays mostly forward (faster cart). The throws are aimed with the crosshair, not by turning the view.
1. Apple hits S3 about 44 steps before the photo.
2. Pester Ball hits S1 about 5 steps before the photo. An apple here bounces back toward the camera and covers a Shellder (costs about 200).
3. S2 is not hit. Bouncing the apple from S3 into S2 works in the game, but gave a worse spin angle than no hit.
4. Zoom, small aim, photo at step 438 of the ride.

## Mechanics measured
- S1-S4 jump when the cart is within 1000 units (horizontal) of (4840,-3473), (4553,-3205), (4678,-3444), (4919,-2884). No luck. Spin 2 degrees a step; a hit adds 6 a step for 60 steps.
- Shell animation = (63 + n + d) mod 79: n = steps since q 1.4134, d = extra steps lost after q 1.0. Bob follows total time: eye height 100 + 15 sin(2 pi t / 240). Letting R go before q 1.0 shifts only the bob, after q 1.0 both.
- The stick moves the crosshair first; the view turns only when the crosshair is more than 50 from the centre. The crosshair alone aims throws up to 0.255 rad off centre.
- Pressing Z recentres the view on the crosshair within about 8 steps and locks the speed (gain only about 0.0017 q).
- Photos are recorded only on even steps here: press A one step after the wanted even step.
- Lag apples: every snap spot in blocks 1-2 throws the cart backward, and slow throws need the view turned back, which loses more ground than it gives. Not useful here.

## Limit
Best aim found in the scorer for this ride's group: 5370, in single spots only. Two-hit rides in the simulator: about 5360 to 5374. That is a search, not a proof. Second group about 5300 and tail biter (1200 pose) 4830, both simulated only.

## Biting Shellder (Pokemon 603) as an extra in the back: checked 2026-12-28, simulated only
Idea from Roundy. The scorer counts it as a Shellder, and any extra that shows at all gives about 200 or more. Best pictures that include it (all hits assumed free, search, not proof):
| Bite spot | With jump times real rides can give | With free jump times |
|---|---|---|
| 1 (4778,-3834) | 5015 | 5910 |
| 2 (5480,-1544) | 4350 | 4330 |
| 3 (5498,-2003), rare fishing spot from the Slowpoke TAS, turn angle guessed | 4605 | 5120 |
Not in the 5360 shot: spot 1 is behind the cart, spot 2 is about 0.85 rad to the side. The 5910 needs S1/S2/S3 at steps 53/108/74 with the cart at q 2.26; real rides get there about 45 steps too late, and every snap spot here throws the cart backward. At 5015 S2 has already gone back under water. The Slowpoke lure was not tested in the game. Scripts: bt.py, bs.py, bs2.py, simB.c, simB2.c.

Moving the Slowpokes (2026-12-28, ground map and simulator only): the two banks are not connected, closest gap about 313 units (6660,-3640) to (6940,-3500), and walkers check about 70 to 130 ahead. Slowpoke only fishes near its own marker or where the ground blocks it on the way there: spot 3 is that case for the right one; no such spot was found around spot 1. Spot 3 is about 0.7 rad left of the 5360 aim. Longer search with spot 3: 4600.

## More ideas from Roundy, 2026-12-28 (code reading and simulator, nothing tested in the game)
- Earlier arrival: jumps start only from "cart within 1000 units" (hidden launchers, id 1020). At q 2.262 Shellder 2 is at step 167 or more on any route at full dash (mint.py; exact for the cart model); the 5910 shot needs 108. Dropping Shellder 2 and leaving the other jump times free still gives only 5270 with the bite at spot 1.
- Track section line: the game moves Pokemon, their stored targets and the biter (603) correctly when the cart enters the next section, so no displaced bite.
- All four flying Shellders: 4380 with jump times real rides can give, 5290 with free jump times. In the 5360 shot S4 is about 0.55 rad left of the main one, so the main one leaves the centre.
- Four flying plus the bite at spot 3: about 3900. Best with spot 3 and three flying: 4600.
All searches, not proofs, except the route bound.

## Ceiling check, 2026-12-28 (simulated, search, not proof)
- All Shellder sources on River (spawn lists, sp.py): S1-S4, 4 launchers in the second group (70% Shellder, 30% Cloyster), 2 Slowpokes, and one Shellder at (2590,2270) that jumps by itself for about 263 steps when section 4 loads (cart entering section 3, about 3700 units away): useless for a group.
- Optimistic ceiling (ce.py): each Shellder may be as early as the cart's top speed allows, separately for each one, with perfect hits, bob and aim. First group about 5500 to 5600 at q 2.31, looking back at the group; the bite was not in the best shots. Second group 5140 this way (5280 in the longer search above).
- Real rides started from the ceiling shots (jr.py) fell back to the known shot, 5340 to 5366.
- The one-step cart jump photo was only searched roughly.

## Second group (last stretch of River): rechecked 2026-12-28, simulated only
Best 5280 (game scorer on a simulated photo), all three hits assumed free. Agrees with the earlier search (about 5300). It also needs all three to appear (70% each). Search, not proof. Scripts: bg.py, bg2.py.

## Files
- inputs/N4.root: inputs from power-on to the start state. inputs/vo_c4_2_*.x: the ride with small aim changes (vo_c4_2_2_2.x is the one used; pickles with photo record and inputs).
- tools/rides: k2.py (start state), bat.py and live.py (ride a plan in the game with the simulator beside it), vo.py (same ride, other aims), fin2.py (writes the BK2 with Oak's screens), chkm.py (plays it back and compares the photo), vid.sh (video).
- tools/sim: pl.py (routes), fl.py (throws), rp4.py (search), vwf.py (fine aim), RP2_*.p (plans; the ride is RP2_c.p number 4).
- Paths inside point at /tmp/sh/s, /tmp/cl and /srv. The shared simulator is /mnt/project-files/snapsim.
