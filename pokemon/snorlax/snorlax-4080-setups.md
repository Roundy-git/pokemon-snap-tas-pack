# Snorlax 4080 setups (Beach, US version)

## Taken in the game with controller inputs
Both runs went from the lab menu to the photo without loading a state in between (mupen64plus, Roundy's save, starting from a state on the lab menu). The photos were read out of the game's own photo list and scored by the game's scoring routine: 4080.

| | Clear / total px | Camera eye (x, y, z) | Look at (x, y, z) | Hex eye / look-at |
|---|---|---|---|---|
| Run 1 | 793 / 949 | 361.2643, 216.3464, -481.3480 | 347.2903, 216.6111, -467.0421 | 43b4a1d3 435858ae c3f0ac8b / 43ada52a 43589c6e c3e98562 |
| Run 2 | 794 / 949 | 361.6900, 216.3690, -481.5216 | 347.7128, 216.6359, -467.2190 | 43b4d853 43585e76 c3f0c2c4 / 43addb3d 4358a2ca c3e99c07 |

Timeline of run 1, in drawn frames (30 per second) counted back from the photo:
- Flute pressed three times early in the course (1109, 1049 and 989 frames before), well before Snorlax can hear it. This moves the flute to the third song. It then stops by itself.
- 115 frames (about 3.8 seconds) before: flute pressed once more. It plays the third song and wakes Snorlax straight into the third dance.
- 50 frames (about 1.7 seconds) before: zoom in and hold.
- Photo: first pass through animation time 25.0, with the cart at x = 361.26.

Because the dance starts by itself after the wake-up animation, animation time runs 0.2, 0.6, 1.0 and so on, which is what makes exactly 25.0 possible. Pressing the flute while Snorlax is already awake gives 0.4, 0.8, 1.2 and so on, which skips 25.0 on the first pass.

`snorlax-4080-inputs.csv` has every input of run 1 per drawn frame (30 per second). It won't sync as it is in another emulator, so use it as a reference. `snorlax-4080-photo.bin` is the photo record.

## Lag and RNG
Tested in the emulator by making the emulated CPU slower. Not tested on a console.

- The game does not skip ahead when it lags. It does the same two logic steps per drawn frame and just runs slower, so the cart and Snorlax's dance slow down together.
- Replaying run 1's exact inputs with light lag (up to about 12% slower) gave 4040, because the timing slipped by about one frame.
- Retimed for that same light lag, it scored 4080 again: 793 / 949, eye 362.1223, 216.3919, -481.6984, look at 348.1411, 216.6621, -467.3997, photo pressed one frame later.
- With heavier lag (roughly 1.5 times slower), the dance start slipped by one logic step and the drawn animation times became 24.8 and 25.2, skipping 25.0. No 4080 was looked for in that case.
- RNG: changing the random seed gave the same 4080 photo in 5 of 5 runs (3 changed shortly before Snorlax, 2 changed at the start of the course). That script re-aimed during the run. With fixed inputs (the BizHawk BK2), changing the seed moved the cart and gave 4020-4040.

## Setups from the search
Each setup was scored by running the real US ROM's own scoring routine on a photo record with these values, twice, with identical results. These four came from a simulated search. The two at the top of this file were then taken in the running game with controller inputs.
The same setup scores Roundy's saved 4060 photo at exactly 4060 (790 clear of 955).

Same in every setup:
- Pokemon: Snorlax, third flute song dance (model animation 0x8017BB20, pose 133, 1200 points), animation time 25.0
- Snorlax position (-230.643, 99.999, -14.092), yaw 2.712 rad (this is the normal spawn position and facing, it never changes)
- Position values are floats in the world block that Snorlax is in. "Look at" is the point 20 units in front of the camera, as stored in the photo record.

| # | Clear / total px | Size | Camera eye (x, y, z) | Look at (x, y, z) | Camera yaw, pitch (deg) |
|---|---|---|---|---|---|
| 1 | 795 / 950 | 840 | 360.8353, 216.3245, -481.1860 | 346.8674, 216.5902, -466.8743 | -44.304, 0.761 |
| 2 | 793 / 948 | 840 | 359.4852, 216.2535, -480.6443 | 345.4417, 216.6166, -466.4089 | -44.611, 1.040 |
| 3 | 791 / 946 | 840 | 360.8845, 216.3271, -481.2057 | 346.8354, 216.6913, -466.9758 | -44.634, 1.044 |
| 4 | 793 / 949 | 840 | 362.3694, 216.4052, -481.8015 | 348.3917, 216.6724, -467.4993 | -44.342, 0.765 |

Exact floats (hex), eye x y z then look-at x y z:
1. 43b46aec 43585312 c3f097d0 / 43ad6f06 43589718 c3e96fe9
2. 43b3be1a 435840e3 c3f05279 / 43acb888 43589dd8 c3e93456
3. 43b47136 435853bb c3f09a56 / 43ad6aed 4358b0fc c3e97ce8
4. 43b52f47 435867bb c3f0e699 / 43ae3223 4358ac20 c3e9bfea

Roundy's 4060 photo for comparison: eye 352.7584, 215.9019, -477.9810, look at 335.6471, 216.3981, -467.6390, yaw -58.852, pitch 1.422, animation time 25.0, 790 / 955.

## Size maths
With 768 or more clear pixels, size = clear / total x 1000, rounded to the nearest 10. So 840 needs clear / total of at least 0.835.
- 814 / 978 = 0.8323, size 830
- 816 / 978 = 0.8344, size 830
- 817 / 978 = 0.8354, size 840
- 814 / 974 = 0.8357, size 840
