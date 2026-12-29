# Squirtle (Valley) TAS: 6110
Score 6110 = (1000 size + 1100 pose) x2 + 1910 same-Pokemon bonus, 4 Squirtles. WR 5930 (https://www.youtube.com/watch?v=TDnWGy0xa28), no earlier TAS.

- Squirtle6110.bk2: BizHawk 2.10, Ares64, author Roundy. The photo plays back byte-identical to the one scored.
- Squirtle6110.mp4: ride and Oak, with sound. Squirtle6110_photo.jpg, Squirtle6110_oak.jpg: stills from it.
- work/: tools, saved states (st/), search pools.

## How it works
1. Five Pester Balls throw 4 swimming Squirtles onto the right bank (state st/pa).
2. Three more throws (plan v2.p: Pester Ball, apple, apple) lure them together, with C turns holding the cart.
3. Look left, zoom, photo while all 4 are in the "notices the apple" pose (1100). Some are in mid jump, so the back ones can show above the front ones.

## Rules found
- Red dot rule (pokemon_detect.c): the last drawn Pokemon that changes 32 of the middle 8x8 screen pixels becomes the main one, even if a bigger one is there.
- Pose 1100 is "notices the apple" (animation 9), not eating.
- Poke Flute freezes free Squirtles until the next throw.
- Only every 2nd step is drawn; the photo shows a drawn step.
- 36 of 38 real photos read within 20 points in work/rdp.c + work/evq.py (red dot, apples, all jump frames).

## Room left
Searches in this setup level off at 6140 simulated. That plan gave 6020 in the game, because the drawn step fell one off. Placed layouts reached 6250 with the older photo score; nobody has shown they are reachable. Only one way of bringing them ashore (st/pa) was searched deeply.

## Order of work
xq.py (search) > r2.py (ride) > qaim.py (aim; needs a neutral first step) > finq.py (real photo) > fin3.py (BK2) > chkq.py (playback) > vq_vid.sh (video; copy ffmpeg to app/dll first)

## More notes
- Swimming ones: a ball hit throws them along the ball's direction. An apple hit makes them dive.
- On land: a ball puts one down for about 360 steps, then it runs 300 units. An apple hit holds it 120 steps, then it reacts again.
- Three Squirtles reach about 5820 at most. With all five, the best real photo in the older emulator was 5500, and no direct hits were found that put all five on one side (search, not proof).
