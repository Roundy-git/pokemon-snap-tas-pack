# Bulbasaur (River): 6120, 2026-12-29
**6120 = (1000 size + 1200 pose) x2 + 1720**, on Oak's screen with real inputs. Beats the WR 5910. The BK2 replays the photo identically. Picture: Bulbasaur6120_photo.jpg. Simulator, search and how-to: sim2/README.md.

- Same photo as the 6010 below: front one at the top of its happy jump (1200 pose), one running in behind, the third eating beside it. All three are gathered about 600 steps earlier.
- Room left: the search tops out at 6130 from several starts (search, not proof). Placed by hand 6250 to 6280. The missing points are in the back one (about 560 of 768 pixels).
- Lower on paper: two running in under the jump about 6050, two jumping at once about 6090, one knocked down by a ball about 5960.

## Exact rules (simulator matched 750 steps of a real ride within 1 unit)
- Two of the three are buried and need a direct ball hit.
- A direct ball hit on a free one throws it about 500 units in the ball's direction over about 38 steps. It then lies and gets up, deaf for 239 steps in all. This can move one on purpose.
- An apple landing within 600 calls every free one, also while running or eating. A direct apple hit makes one deaf for about 114 steps.
- They push apart below 180 (in 3D). The collision centre rises about 200 at the top of the jump, so others can slip under a jumping one.
- Keep them busy with apples (idle under 120 steps) and nothing is random, so whole rides can be planned.
- When the same animation starts again, it runs one tick ahead.
- A new random start gave more than polishing. Gather all three early first (`ga.py`), save many such starts, then search the photo.

---
# Earlier version
# Bulbasaur (River) 6010, 2026-12-26
Beats the WR 5910. 6010 = (960 size + 1200 pose) x2 + 1690, on Oak's screen with real inputs. No Bulbasaur TAS was known before.
- `Bulbasaur6010.bk2`: BizHawk 2.10, Ares64, 5449 inputs, author Roundy, photo at input 2919. Playing the BK2 gives a byte-identical photo.
- `Bulbasaur6010.mp4`: video with sound. `Bulbasaur6010_photo.jpg`: the moment of the photo.

## Strategy
Only 3 Bulbasaurs exist. All are in the photo.
1. Pester Balls (inputs 979 and 1457) dig out the two buried ones, an apple gets the third.
2. Eight apples in total walk the group to one spot next to the track. C_Left / C_Right turns hold the cart back meanwhile (it stands 16 of 18 steps per turn).
3. The last apple (input 2663) is timed so the front one is at the top of its happy jump (1200 pose, frame 104 to 105 of 176), one is still running in behind on the left, the third eats in front on the right.
4. Zoom at about 2885, one smooth push up and left, photo.

## Mechanics
- An apple landing within 600 calls every free one. An apple that directly hits one makes it deaf to apples for about 114 steps.
- Eating loop 176 steps, jump at about 95 to 115. Run 2.64 per step, they stop 70 from the apple and push each other apart below 180.
- Zoom does not stop the cart here: q moves about .0003 per step.
- Good photo spot: q 1.374 to 1.383, sideways .08 to .2, yaw -1.75 to -1.81, pitch .23 to .24.

## Limits
About 12 real groups were photographed. Their best aim in the game's scorer was 6030 at most, and 6010 was the best that real inputs hit. On paper realistic groups reach about 6100 to 6135 (search, not proof).

## Files
work/ and tools/: s/sb.c (photo and crowd simulator), fl.py (repeat the last throw), shot.py / it.py (zoomed photo and aim tuning), fin.py (join inputs, BK2). work/states and work/st: savestates and their inputs, work/shots/N2_11_6010.p is the final photo run. Scripts expect /srv/bb and /srv/bz.

## More notes
- The crowd can be simulated within 0.1 units. The scatter comes from the throw, so repeat the last real throw with small changes and keep the best groups (`fl.py`).
- Aim: feed the photo's real view back into the target (`it.py`). Two or three rounds reach the wanted aim.
