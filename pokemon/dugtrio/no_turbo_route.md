> Superseded for people: use human/setup.md (no R, no stick turn that moves the cart).

# Dugtrio, no turbo (recommended route)

4900 (990 size + 1000 pose, x 2, + 920) in one unbroken emulator run with controller inputs, twice, with identical photos. Not tried on console or by a person.

## Inputs
1. No turbo and no input until the big doors before the last room. Press C-left when the doors fill the view (no_turbo_first_c_left.jpg). The cart slides to its left limit and stays there.
2. Diglett 1 keeps popping up every 5 seconds. Use its third pop-up after the doors open. About 1.5 s before it (roughly 15.6 s after the C-left), throw a pester ball at the Pikachu next to it.
3. C-up just before Diglett 1 pops up, then hold Z and keep holding it. The cart is now locked moving forward at a fixed speed, wherever you look.
4. Photograph Diglett 1, 2, 3, the single Dugtrio and the pair without letting go of Z. The timing and aim of these photos do not move the cart.
5. Let go of Z and press C-up 0.6 s after the pair photo (taken as the pair pops up).
6. C-right about 2 s later. Exact timing does not matter.
7. C-up 0.6 s (18 drawn frames) after the C-right. This gap sets the left/right position.
8. Hold Z, aim as in dugtrio_4900_no_turbo_shot.jpg, shoot as the trio starts looking around (5th drawn frame), 3.0 s after the last C-up.

## What one drawn frame (1/30 s) of error does to the cart
Position is how far through the block the cart is. The shot tolerates about 0.0007 forward/back and about 0.01 left/right.

| Input | Effect |
|---|---|
| First C-left | 0.0002 |
| C-up before Diglett 1 | 0.00005 |
| C-up after the pair | 0.0003 |
| C-right | none |
| Gap from C-right to C-up | 0.01 left/right |
| (Turbo release, old route) | 0.002 |

## How repeatable
Full rides with real inputs and random errors on everything (first C-left +-3 frames, throw +-10, C-up +-4 and +-2, C-right +-2, last gap +-2, photo +-1, aim about 1 pixel): 56 rides. All 56 hit the Pikachu and got the whole chain. Median 4830. 4700+ 55, 4800+ 46, 4830+ 33, 4860+ 2, best 4860.

Larger simulated sample with similar errors (1,160 photos per route):

| Route | 4800+ | 4830+ | 4860+ | 4880+ |
|---|---|---|---|---|
| No turbo | 87% | 50% | 8% | 0.9% |
| Turbo route, including turbo release errors | 52% | 18% | 2% | 0.1% |

4890+ came up in under 0.1% of these. With every button on the right frame and only aim off by about 1 pixel it is about 1.2% (4900+ 0.3%). Error sizes are guesses. The earlier guess of 1 in 250 to 1 in 750 for a 4890 was too optimistic for errors this size.

## RNG and cart rules
- RNG seed: 4 different seeds with the same inputs gave the same position, animation and score. It does not affect this shot.
- Speed is 1.25 facing forward, 1.0 sideways, 0.75 backward. A C-button turn stops the cart until the turn finishes. Zooming locks speed and sideways drift at their values from just before the zoom.
- The Diglett cycle starts when the cart enters the block before the doors' block, so the cart always meets a given pop-up at the same place if nothing is pressed after that.
