# Diglett (Tunnel): 3,940

Beats the 3,920 of the WR (https://www.youtube.com/watch?v=pYdsuWx8S_E) and the TAS (https://www.youtube.com/watch?v=lnGk6Dan9Cs).
Taken in BizHawk 2.10 (Ares64) with controller inputs, 2026-12-24. Size 970, pose 1,000, x2. Not tried by a person or on console.

- `Diglett3940.bk2` (author Roundy), `diglett_3940_bizhawk.mp4`, `diglett_3940_photodata.bin`

## Why only size can improve
- Pose is already at its 1,000 maximum, there is no special bonus, and the code only ever has one Diglett up at a time, so no same-Pokemon bonus. Hard cap 4,000.
- 3,920 is size 960. The second Diglett is the best one. The first tops out near 3,680 and the third near 3,740 (simulated).
- About 34,000 photos scored with the game's own code: many 3,940, no 3,960. Not a proof.

## Inputs (whole course: no R, no items, two photos)
1. Tap C-left, then C-up a third of a second later, just before the second block. Only there to shift the Diglett timing by an odd number of ticks (see below).
2. C-left at the doorway. The cart slides to its limit on that side.
3. C-up, then hold Z to the end.
4. Photo of the first Diglett. That makes the second one pop up.
5. Aim, and take the photo as the second one rises.

## What it depends on
- Photo at rise-animation time 4.8, course progress about 3.522, cart at its side limit.
- Photos can only land every 2nd tick, so a run gives either times 3.6/4.8 or 4.2/5.4. 3,940 was only found at 4.8. Step 1 picks the right set. Without it the run gives 4.2/5.4. On console, lag would decide which set you get.
- Aim window for 3,940 is about 0.03 degrees wide and 0.01 high. C-up timing: 4 frames in a row work (5446 to 5449), each with its own exact aim.

## For a person (simulated with a guessed aim error of about 0.11 degrees, so treat the odds as unproven)
- 3,900+: roughly 25-50% when the C-up is within about half a second. 3,880+: about 65-80%. 3,920+: rare. 3,940: close to never.
- The cart spot is not the hard part: where you look between the two photos did not change it at all (15 tests).

## Tools
`tools/` has the search scripts (dl3.py, d5.py, d6.py), odds (h1.py, h2.py), the BizHawk scripts (a1.py, q4.py, s3.py, e1-e3.py, build.py) and `arp2_skip.patch`, which makes the scoring rig faster (about 57 photos/s per process) by skipping drawing that scoring does not use.
