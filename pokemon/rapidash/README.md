# Rapidash (Volcano), WR 5680
## Best: 5840 (2026-12-26), front view, 4 apples
5840 = (990 + 1200) x2 + 1460, shown on Oak's screen when Rapidash5840.bk2 plays from its start. Files: Rapidash5840.bk2, Rapidash5840.mp4, photo_5840.jpg (view around the photo). Everything below is in front/.
Steps count from the course start (S0). Path index of a runner = step - 4 while it has not been stopped.
- k7 apple: p2 rears at 59. k137 apple hits p2 (170), so p2 is let go at 297.
- Look left (yaw up) k139-190: the cart drifts across the lane (lat .64 to about .42).
- k230 apple: bounce 1 stops p1 at 249, bounce 2 stops p3 at 296.
- k278 apple dropped near the cart: stops p2 again at 299.
- Two steps of R at k232 set the distance (about .0033 of p each). Z at k296, one smooth push, A at k316. The photo only lands on even steps.
Scripts: h1g.py g "(1,2)" 171 (state Yg2), h9.py i Yg2 1.9 180 (Wi212), k3.py (K3), h11.py t K3 "[(2,244,290)]" (Lt0), h12.py l Lt0 296 316 ... (photo), fin5.py (replay from the start, identical photo), oakb/oak2b + mk5840.py (BK2).
Simulated ceiling for this layout with timings the apples can make: about 5865 (ls5.py), photo timing and cart spot have to match together. Whole-course search of three rearing Rapidash: ub2.py; the only better layout needs p2 stopped at path index 41, too early for any apple.

## Older: 5800, back view, 6 apples
Done 2026-12-25: 5800 = (970 + 1200) x2 + 1460. Oak's screen shows 5800 when Rapidash5800.bk2 plays from its start in BizHawk 2.10. Three rear together, a 4th stands far behind (mostly hidden: 12 of its 31 pixels show, so it adds under 100 points).
Files: Rapidash5800.bk2, Rapidash5800.mp4, photo_5800.jpg (camera view just before the photo). photo_5720.jpg is an older result.

Chain of states (states/NAME.State, NAME.k = pickle (step, inputs, stick, events); inputs start at S0 = course step 0):
- T1b: g1.py b 52 133 100      apple k7 (p2 rears), direct hit on p2 at 139
- T2a: g2.py a T1b 116 137     long left throw k141 lures f1 (the 4th)
- T3a/T4a: g3.py a T2a 1800 2600 226 1250 1850 268   k188 holds p3 at 244; k255 holds p1+p2 at 270
- T5e: g4.py e T4a 290 440 364 .055   look back
- Uf2: g5.py f T5e 420 ...     k370 last apple: p1+p2 rear at 401, p3 at 423
- photo: fin3.py c 0 (R until 411, Z 424, one smooth stick curve, A 462). Chosen totals (-642, 322).
- fin4.py replays all of it from the movie's start state and checks that the photo record is identical; oak.py and oak2.py do the menus; mk5800.py writes the BK2 (needs fin2.p, oak.p, oak2.p).
The best photos found with nearby aims were also 5800. One synthetic aim showed 5810, but no real replay reached it.
Needs the scoring rig and /srv/bz set up by setup.sh / setup_rig.sh. rs2.c/rs2.py = fast rasterizer.

## Human version of the 5840 plan (2026-12-26): RapidashEasy5740.bk2 / .mp4
4 apples, no C turns, no zoom push. Steps from course step 0 (60 per second), scripts and noisy runs in human/:
- 7 apple 1, slightly above centre (pitch ~.10; too low = first Rapidash stopped ~20 steps late, big loss). 9-79 hold R.
- 131 apple 2 at the reared Rapidash (p2), direct hit at 166, held until 294.
- 206 apple 3, stick held fully down, any aim yaw .75-1.1, stops p1 at 247.
- 275 apple 4, yaw .56 pitch -.22, one bounce stops p3 AND p2 at 296.
- 298 Z, 314 A. Photo yaw .455-.48, pitch -.02..-.03: real photos 5680-5740. Right of the edge the game picks the small middle one (about 5150).
Noise tests with real photos (hm.py, rl_.py): errors 1.3 frames / .008 rad: 59 of 85 set up right, usual ~4700, best 5650. Errors .7 frames / .005 rad (24 runs): usual ~5000, 4 at 5600+, 2 at 5680+.
hs2.py/fine.py snapshot scores are too high near the edge: only trust land.py / kA runs (real photos).

## Throw margins, measured in BizHawk (2026-12-26)
Easy version, one thing shifted at a time, best of 5 photo aims about .015 rad apart (so read these as +-30). Clean run 5730 in this test, 5740 at its best.

| what | early / short | late / long |
|---|---|---|
| apple 1 (runner 2 should stop at step 60) | stop at 59: 5500, any earlier throw: lost (stops at ~80) | stop at 62: 5610 |
| R hold | 3 frames short: 5490 | 3 frames long: 5590 |
| apple 2 | 1 frame: 5700 | 1 frame: 5600 |
| apple 3 | 3 frames: 5610 | 3 frames: 5650 |
| apple 4 | 1 frame: 5520 | 1 frame: 5630 |

Beating 5680 therefore needs apples 1, 2 and 4 within about one frame. Nothing found makes that wider:
- runner 2 can't be stopped before step 59, whatever the aim (a1map.py, a1mb.py)
- flute, Pester Balls and apples lying in the path do nothing
- keeping runner 2 up through the photo with a later second apple: simulated top ~5500 (w8.py)
- waiting for them to look bigger: photos 6 to 18 frames later score lower (landt.py)
- another spot (first apple step 7 stick 60, R to 84, apple 3 at 209): clean 5690-5700, but 0 of 21 runs with 1-frame errors reached 5680 (best 5650, 14 set up right with a slightly later first apple). The simulator promised 20%, so do not trust its hit rates.

Which Rapidash is main (real photos): the small middle one wins if it fills 11+ of the 16 centre pixels, otherwise a big one touching the centre wins. rs2.c in human/margin has this rule. About 89% right on the left side, about 63% on the right side.

## Margins of the 5840 strategy itself (2026-12-26), files in human/tas_margin
All throws in the real game (BizHawk). Best photo per case = the game's own scorer on the real photo record with the aim moved a little (checked against real photos: 24 of 27 within 50).
- Main: left one. The photo stores a "cursor locked" flag (header bit 0x20). If set, the first listed (= locked) Rapidash is the main, whatever the pixels say. On screen: dot in the cursor RED = locked, GREY = free. It locks on the middle one when the aim line passes within ~48 units of it, never beyond ~62 in 662 photos. Grey just left of the middle one = left is main (cursor_lock.png).
- Right one as main at the TAS spot: best found 5310.
- Photo: 36-40 frames after the last throw (A at 314-318, best 316). At 324 a perfect setup tops out ~5480.
- Middle stops at 248-252: little effect. Right must stop at 295-297 (second bounce of apple 3). At 298-299 (only caught by the last apple) max ~5590.
- Apple 3 aim: right's stop moves ~1 frame per .015 rad (3-4 cursor px). Too far right / too high / too late = bounce misses the right one.
- One change at a time, best photo: apple 1 +1: 5700, +2: 5560, -1: lost. Apple 2 +1: 5710. Apple 3 +1: 5740 (with matching aim -2..+2 all reach 5680). Last apple -1: 5680-5720, +1: 5780, +2: 5710, +3: 5630. Final R 0-3 frames: 5760-5810.
- Pairs: apple 2 +1 with last +1: 5800. Apple 1 +1 with last -1: 5790.
- Random errors, 1 frame and .008 rad on everything (mc.py): apple 1 exact 10 of 33 tries >= 5680; apple 1 off 0 of 21. 2-frame errors with apple 1 exact: 1 of 12.
- In the 24-run batch with apple 1 exact: apple 3 early 5 of 12, on time 1 of 6, late 0 of 6.
- One last apple stopping both outer ones together: max ~5640-5680.

## Five-apple version (2026-12-27): RapidashFive5800.bk2 / .mp4, five_cues.png, tools and data in human/five
Same photo spot as the 5840. 5800 = (980+1200) x2 + 1440 on Oak's screen, played back from the BK2. Reason: apple 3 of the 4-apple plan has to stop the middle AND the right one, and its aim is very tight. Here an extra apple stops the middle one, so the next apple only has to stop the right one.
Frames count from the start of the course (BK2 frame 292 = 0), 60 per second:
- Stick up from the start, A at 7 (left one stops at 59, as before). Then C-Left, hold R.
- 78 C-Right (back to the front), keep R. 136 apple 2, hits the left one.
- C-Right right after it, keep R, aim yaw -.30 pitch -.07 (on the hillside, see five_cues.png), 183 extra apple, let go of R. Stops the middle one at 250.
- C-Left right after it, aim left of the left one, a bit under it (yaw .957 pitch -.136), 230 apple, then R for 4 frames. Second bounce stops the right one at 297.
- Swing to the left one's feet (yaw .52 pitch -.19, sideways does not matter from .35 to .68), 278 last apple, left one stops at 301. Photo at 318, grey dot left of the middle one.
- Apples 2 to 5 are 47, 47 and 48 frames apart. Reload is 45: an A press before that is ignored, holding A does nothing.
Tests, real throws in BizHawk, photo re-aimed a little and scored by the game's scorer:
- Only the apple for the right one, random errors .02 rad (about 5 pixels) and .7 frame: stopped at 294-298 in 41 of 63 throws; apple 3 of the 4-apple plan 24 of 55.
- Whole run, 1 frame and .008 rad on everything, apple 1 exact: beats 5680 in 29 of 87 tries (three tunings: 9/30, 9/27, 11/30); 4-apple plan 14 of 42 (9/33, 5/9). So the overall chance is the same, only the hard part moved. What still loses tries: last apple too early (left one not running yet) or 2+ frames late.
- Whole run with .02 rad errors: 3 of 25 against 1 of 9.
- Extra apple: with yaw -.25 to -.34, pitch -.02 to -.08, throw 182 to 185 the middle one stops at 249-254. Lower than about -.09 it can miss.
- Aim plateau for the right one: at throw 229-231 its stop hardly changes with height between pitch -.165 and -.13; above about -.125 the first bounce already stops it (259-270).
Dead ends: one bounce stopping all three max 5520; left and middle up early with the last apple only for the right one scores 5760 but the left one can't be hit early enough (needs a hit at ~95, earliest ~110); other timelines the apples can reach max 5630; a closer cart line (C-Right at 90) 8 of 30.

## Easier first apple, and other ideas (2026-12-28)
Nothing above 5840 found. Best change for humans: apple 1 (scripts in human/apple1/).
- **Apple 1: stick 65-75 up for 6 frames, A on frame 7 or 8** (instead of 60 for 7 frames, A on frame 7 only). Left one stops at step 59 or 60, real photos 5810 / 5790 in the game's scorer. Frame 9 stops it at 61: 5650. Old throw one frame late stops it at 61 as well.
- The stick can be held at any time before the start; same throw.
- Start: A pressed while the course intro is visible starts the course at once (step 0 = that press), so apple 1 is 7 or 8 frames after it (double tap). A in the black screen gives a fixed start instead.
- Whole plan, other throws with .7 frame and .0108 rad errors (mcg.py, same errors for each): stop 59: 8 of 24 tries >= 5680, stop 60: 6 of 24, stop 61: 2 of 24.
- Apple 1 with errors (stick height sd 4, let go and A sd .7 frame, 43 tries): old throw misses 65 %, stops by 61 35 %; new misses 33 %, stops by 61 52 %. Full tilt for 5 frames (A on 9 or 10) and 50 for 8 frames are worse.
- Only 3 apples (apple 2 four frames earlier, 2nd bounce of apple 3 stops right and left together): works, best real photo 5700, simulated limit ~5750-5800, 0 of 29 tries with errors >= 5680.
- Dead: one Rapidash running through unstopped (best 5550 simulated), one shaking or stopped a second time (5630), late small bounces (an apple bounces only twice), pausing (A during the ~20-frame un-pause is ignored; menu hides the crosshair).

## Video guide (2026-12-28): RapidashGuide.mp4, RapidashGuide5830.bk2
Run with the intro shown and the double tap (skip A at BK2 frame 331, apple 1 seven frames later), rest = 5840 inputs: 5830 on Oak's screen. Same with skip at 330: 5800; apple 1 at 8 with the unchanged photo aim: 5310 (middle one became main, the TAS aim sits right on the edge). guide/mk.py makes the BK2, guide/guide.py the video.

## More notes
- Five exist. Two stand free at (1912, 454) and (3427, 262) but cannot reach the road. The other three run fixed paths from the start of the course, about 15 units a step, then vanish.
- Any item bounce within 600 units makes a runner rear for 128 steps. A direct hit during that restarts it, so holds can be chained.
- For people the apple throws are the hard part, not the photo. The 5-apple version did not feel easier in practice: fewer inputs matter as much as aim margins.
