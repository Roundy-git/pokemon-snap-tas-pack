# Zubat 5120 (Cave), real inputs, BizHawk 2.10
990 size + 1000 pose, x2, +1140 same Pokemon, on Oak's screen. Old TAS 4970, our earlier run 5100 (Zubat5100.*).

1. Photograph both early Zubats with the red dot (T 604 and 672), then hold R.
2. R starts 6 inputs later than the first try: this sets the wing flap. The flap must be in the compact pose (phase 2, 10, 18 or 26 of 32) on a drawn frame.
3. Last block: 3 inputs of R, C-Up, small upward nudge (32 inputs of stick 50), C-Up right after the upper left Zubat spawns, C-Left x2 at the upper right one, C-Up just before the low one. Spawn gaps 10 and 60 steps (5100 run: 9 and 59).
4. Hold with 26 C turns, one every 18 inputs, first 6 alternate left/right, then wait 2 inputs. Photo z about -2129.
5. Face front, throw one apple at T 3986. It hits the low Zubat, bounces into the upper left one. Dips 59 and 119.
6. Zoom, one tiny nudge of the stick, photo at T 4036, aim yaw .0836 pitch .4583.

Fourth Zubat (carries Pikachu): circles around block-4 z -6800..-7400, about 5000 units behind the photo spot. Never joins.
Facts: the throw goes where the crosshair points (target at 0x80382C1C), not where the camera points. Zoom centres on the crosshair. The Zubat with most centre pixels is the main one. mkbk2.line wants CU/CL/CR names, not C_Up.
Build: tools/full2.py, end2.py (Oak), mkfin2.py (.bk2), vid2.sh (video, run as user ubuntu). Search: p5.py/p6.py (spawn gaps), w2.py (real throws), rz.py/rf.py (real scorer around a photo), fc.py (last aim). data/ has states and logs.
Ceiling: search, not proof. Simulated best about 5130 for gaps that are reachable; real scorer peaks at 5120-5130 here.

## More notes
- Each Zubat flies a fixed path that depends only on the steps since it appeared. All three share one wing flap, set when the last section loads.
- Spawn order is upper left, upper right, low. The order cannot change, only the gaps.
- Both early Zubats must be photographed with the red dot, otherwise the later ones do not appear.
