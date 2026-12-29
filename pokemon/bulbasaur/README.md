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
