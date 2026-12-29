# Dratini (Valley) 4,800

Taken in BizHawk 2.10 (Ares64) with button inputs only, 2026-12-25. Oak: size 1,000, pose 1,200, x2, same Pokemon 400 = 4,800.
Before: TAS 4,780 (YTtAykLtcfM, +380), WR 4,740 (R6k8g2bVJ44, +340).

- `Dratini4800.bk2` (author Roundy, 10,652 inputs), `dratini_4800.mp4` (recorded by playing the BK2 from its start), `dratini_4800_photodata.bin`, `tools/4800/`.

## Route (T = logic counter 0x80040CF4, 60 a second). No R at all.
Button presses in the whole course: 10 pester balls, 1 C-right, 2 apples, Z, photo.
1. No inputs until T6094. Pester balls at T6094, 6246, 6351, 6399, 6451, 6503, 6555, 6717, 6781, 6841. They only set the luck.
2. C-right at T7042, just before the last section. This one turn places the cart for the photo.
3. Slow stick turn toward the Dratini. Apple at T7538: lands, calls nothing, uses one random number.
4. Apple at T7600: lands at (-5251, -378) at about T7621, calls a Dratini that does the 1,200 jump, facing 241 degrees.
5. The fixed Dratini surfaces at T7668, facing 219 degrees.
6. Z at T7703, tiny stick correction, photo at T7734. The aim has to be right within about 0.0005 rad sideways, so this is TAS only.

## How the luck was found
With no R, the random numbers in the last two sections are the same whatever the camera does. Only throws and landings move them. `tools/4800/tr3.py` plays random pester ball orders and `dfs.py`/`pipe.py` work out from the current random number whether 1-3 apple landings can give both Dratini the right jump and facing. 3 matches found, 1 used.

## Limits
- The simulator tops out near 4,800 with a legal apple landing (best 4,806 before rounding). Search, not a proof.
- A third Dratini is not possible in normal play: only one called Pokemon fits at a time, and it frees the slot only as it leaves.
- Not tried on console, by a person, or with added lag.

---

# Earlier version: 4,790

Taken in BizHawk 2.10 (Ares64) with button inputs only, 2026-12-25. Oak: size 1,000, pose 1,200, x2, same Pokemon 390 = 4,790.
Before: TAS 4,780 (YTtAykLtcfM, +380), WR 4,740 (R6k8g2bVJ44, +340).

- `Dratini4790.bk2` (author Roundy, 6,169 inputs), `dratini_4790.mp4` (recorded by playing the BK2 from its start), `dratini_4790_photodata.bin`, `tools/`.

## Facts (read from the code, checked in BizHawk unless noted)
- Size and pose cap at (1,000 + 1,200) x 2 = 4,400. Everything above is the second Dratini's visible size, so 5 more pixels is about +10.
- One Dratini lives at the end of the river. A second one comes only from an apple or ball that lands in water more than 500 units from the cart: 10% Dratini, 10% Goldeen, 10% Magikarp, 70% nothing. Only one called Pokemon at a time, so never 3 Dratini.
- There is a shallow sandy strip near the fixed Dratini. It looks like water but an apple landing there calls nothing.
- Every jump picks 1 of 3 moves: 20% the 1,200 one, 30% a 1,000 one, 50% an 800 one, plus a random facing.
- The luck changes very little in this part of the river, so throws steer it: each water landing is one random number, a pester ball's smoke uses about 100.

## Route (T = logic counter 0x80040CF4, 60 a second)
R held from the start of the course to T2241, then never again.
1. C-right, C-left (moves the cart to the edge nearest the Dratini).
2. Pester balls at T2712 and T2869. These only set the luck.
3. C-right T2919, C-left T2946: the turns stall the cart a little, so the apple can land in the right spot later.
4. Apple T3046 (calls nothing, uses one random number). C-right T3056, slow stick aim.
5. Apple T3142: lands at (-5256, -393) at T3164, calls a Dratini that does the 1,200 jump.
6. Z from T3246, slow stick aim, photo at T3276. The fixed Dratini surfaced at T3214, facing 261 degrees.

## Limits
- With the fixed Dratini facing the best way (185-230 degrees) the simulator reaches 4,800. Nothing higher found with a legal apple landing (random search, not a proof). An earlier 4,810 needed the apple on the sandy strip.
- R is let go once, long before the Dratini.
- Not tried on console, by a person, or with added lag.

## For people (simulated, unproven)
- C-right early in the last section slides the cart to the edge nearest the Dratini (about 1.7 s from the middle). No R and no stick needed for that.
- Best photo spot: along that edge, about 1.1 s further down the river than the TAS and Roundy's 4,600 photo (progress 0.075 of the last block instead of 0.063).
- Once a called Dratini does the 1,200 jump, chance the photo reaches the score, with ~0.01 rad aim error and the fixed Dratini at a random moment:

| spot (progress) | 4,700+ | 4,740+ | 4,750+ |
|---|---|---|---|
| 0.063 | 1.6% | 0 of 4,741 | 0 |
| 0.070 | 2.7% | 0.6% | 0.1% |
| 0.075 | 3.3% | 1.5% | 0.8% |
| 0.080 | 0.7% | 0.3% | 0.2% |

- The right jump itself is 1 in 50 good apple landings (10% x 20%), so 4,740+ is still roughly 1 in 3,000 apples. The model assumes the apple lands in the best place (give or take ~15 units) and the photo is taken within about 1/30 s of the best moment.
- Luck can't be set up by hand: starting R 9 frames later, or one extra C press, gave different random numbers by the Dratini section (3 rides compared).
