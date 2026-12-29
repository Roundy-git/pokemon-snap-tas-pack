# Recreating the Snorlax 4080 in a TAS (Beach, US version)

## What the shot is
Score = (size 840 + pose 1200) x 2 = 4080. Snorlax already has more than 768 clear pixels, so size only depends on the share that is visible: clear / total must be at least 0.835. The hill hides about 17% of Snorlax, so the shot is a search for the camera angle where slightly fewer pixels fall behind the hill.

Three things have to line up on the same frame:
1. Dance animation time is exactly 25.0 (third flute song's dance)
2. Cart x is about 361.3 to 362.1
3. Aim is within about 0.01 to 0.02 degrees

If one is off, the photo scores 4060 or lower.

## The likeliest problem: lag makes the game skip 25.0
Animation time goes up 0.2 per game logic step, but the game draws, and takes photos, every second step. So the frames you can shoot on are 0.4 apart:
- 0.2, 0.6, 1.0 ... 24.6, **25.0**, 25.4: works
- 0.4, 0.8, 1.2 ... **24.8, 25.2**: 25.0 is never drawn, so no aim fixes it

Which one you get depends on lag. With little or no lag the first time through the dance gave 25.0. With heavy lag (about 21 drawn frames per second instead of 30) it gave 24.8 / 25.2.

**Fix:** use the second time through the dance. One pass is 355 steps, an odd number, so the second pass lands on the other set of times. With heavy lag, that gave 25.0 and scored 4080 in all three runs I played.

I also tried 4,600 aims at 24.8 and 25.2. None scored 4080. The best was 0.8346, just short.

## Steps
1. Early in the course, before Snorlax can hear it (more than 1400 units away), press the flute three times so it is on the third song. Let it stop by itself.
2. Press the flute once so it wakes Snorlax. It should go from the wake-up animation straight into the dance.
   - Shooting on the first pass: press 115 drawn frames before the photo.
   - Shooting on the second pass: press 293 drawn frames before the photo.
3. Check the animation time on the first few dance frames. If it reads 0.2, 0.6, 1.0, use the first pass. If it reads 0.4, 0.8, 1.2, use the second.
4. Move the flute press by a frame at a time until cart x is about 361 to 362 when the time is 25.0. One frame moves it about 2 units.
5. Aim with Snorlax on the right side of the frame (values below), then shoot.

With extreme lag (about 15 drawn frames per second) the song ended before the second pass got there.

## RAM addresses
Snorlax's addresses were the same in every state I checked, but they are dynamic, so confirm yours by checking that x, y, z match.

| What | Address | Type |
|---|---|---|
| Snorlax animation time | 0x8020C884 | float |
| Snorlax current animation | 0x8020D840 | pointer, 0x8017BB20 = the 1200 dance, 0x8017FEF0 = waking up |
| Camera pointer | 0x80382C30 | pointer (0x80201D78 in my runs) |
| Camera position x, y, z | camera + 0x3C, 0x40, 0x44 | floats |
| Look-at x, y, z | camera + 0x48, 0x4C, 0x50 | floats |
| Logic step counter | 0x80040CF4 | integer, +2 per drawn frame |
| First photo taken: camera x, y, z, look-at x, y, z | 0x800B0598 + 0x08 | 6 floats |

Coordinates reset when the cart enters a new section. Use the ones from the section where Snorlax sits at (-230.643, 99.999, -14.092).

## Aims that scored 4080 when played
Yaw is atan2(look x - cam x, look z - cam z). Pitch is asin((look y - cam y) / 20).

| Lag | Cam x, y, z | Look-at x, y, z | Yaw | Pitch | Clear / total |
|---|---|---|---|---|---|
| None | 361.2643, 216.3464, -481.3480 | 347.2903, 216.6111, -467.0421 | -44.3273 | 0.7582 | 793 / 949 |
| None | 361.6900, 216.3690, -481.5216 | 347.7128, 216.6359, -467.2190 | -44.3407 | 0.7647 | 794 / 949 |
| Light | 362.1223, 216.3919, -481.6984 | 348.1411, 216.6621, -467.3997 | -44.3568 | 0.7740 | 793 / 949 |
| Heavy | 361.2683, 216.3466, -481.3496 | 347.2969, 216.6117, -467.0412 | -44.3171 | 0.7594 | 795 / 950 |
| Heavy | 361.6338, 216.3660, -481.4986 | 347.6552, 216.6310, -467.1973 | -44.3462 | 0.7591 | 794 / 950 |
| Heavy | 361.6485, 216.3668, -481.5046 | 347.6726, 216.6353, -467.2007 | -44.3354 | 0.7692 | 795 / 949 |

## Getting the aim that fine
While zoomed in, for each drawn frame:
- Stick values below 7 do nothing
- Each unit of stick x turns the camera 0.0358 degrees
- Each unit of stick y tilts it 0.0215 degrees

The effect just adds up, so x = 8 for two frames is the same as x = 16 for one. That also means you can only land on a fixed grid of angles, and most grids miss the 4080 spot. If yours does, change something earlier, such as the frame you zoom in or how you aimed before zooming, to shift the grid. In my last search, 3 of 16 variations had a 4080 on the grid.

When comparing with the photo record: with lag, my photo was taken on the frame before the one where I expected the A press to land, so check the saved photo's position, not only the live camera.

## How this was tested
Emulator only (mupen64plus), with lag made by slowing the emulated CPU. Not tested on a console or in Icy's emulator. The light and heavy lag runs were played from save states made earlier in the course. The scores come from the game's own scoring code.
