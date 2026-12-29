# Vulpix (Volcano): 5730, 2026-12-28

5730 = (1000 size + 1000 pose) x2 + 1730 same Pokemon, on Oak's screen with real inputs from power-on.
Beats WR 5700 = (980 + 1000) x2 + 1740 (https://www.youtube.com/watch?v=LC7HWA4fwIE). No TAS existed.

- Vulpix5730.bk2: BizHawk 2.10, author Roundy. Played back from power-on, the photo record is byte-identical to the scored one.
- Vulpix5730.mp4: video with sound through Oak. Vulpix5730_photo.jpg, Vulpix5730_oak.jpg.

## Strategy
All three Vulpix are brought together farther up the course (Roundy's idea) and photographed around q 3.233.
1. Apples from early in the ride lure the first Vulpix (V3) to the other two, long before the cart arrives.
2. 18 apples and 3 Pester Balls in total, 8 C turns. The last throws place all three for the photo.
3. At the photo: V3 is the main one, running sideways to an apple (about 282 units away), V1 has just been hit by a Pester Ball (about 325), V2 runs to an apple behind them (about 380).
4. Zoom, small aim, photo about 46 frames after the last throw.

## Mechanics measured
- Full pose 1000: eating at any angle, or running / hit when facing 0-15 or 90-105 degrees from the camera.
- A Vulpix running to an apple does not flee, so the cart can come closer than 333 units.
- They push each other apart to 102 units. The cart stops if one is nearer than about 56.
- Near their fixed spots at the end (within 1000 units of x -3200..-3500, z 1800..2100) they run there and ignore apples.

## Simulator
- vs.c is an exact copy of the crowd, cart and throws for this area; an.c searches with the photo score.
- A thrown item is one step ahead at launch. Item flights can drift after bounces on scenery: read the item from the game, then replan (live.py sync()).
- Only every 2nd step is drawn and the photo shows the last drawn one: aim for that step (TF in fin3.py). After both fixes planned = real (5730 and 5730).

## Limit
Two more searches from this ride (about 6 minutes on 4 cores) gave nothing above 5730. That is a search, not a proof.

## Files
- inputs/ph_L4_5730.p: ride inputs from the start state, photo record, plan. ph_L4_5710.p: backup photo. vul.p: frame numbers.
- rides/, states/, pool/: ride states and plans.
- tools: mk.sh / mka.sh (build), work.py and pol2.py (search), live.py (ride throw by throw and replan), fin3.py (aim and photo), fin2.py (writes the BK2 with Oak's screens), chkm.py (plays it back and compares), vid.sh (video, run as ubuntu, needs ffmpeg in app/dll).
- Paths inside point at /srv/v and /srv/bz.

## More notes
- The first Vulpix is the one south of section 1. Apples lead it to the other two long before the cart arrives.
- The game works in this order each step: cart, distance, state, path, animation, push. Copying that order made the simulator exact.
- Placed by hand, the WR's layout scores 5860 (5900 if one eater is hit instead) and this layout 5840. Neither was reached by a ride. See `feke/README.md`.
