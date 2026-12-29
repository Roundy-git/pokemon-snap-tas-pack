# Slowpoke (River), 4,400

Slowpoke4400.bk2 (BizHawk 2.10, Ares64, author Roundy), slowpoke_4400_bizhawk.mp4, slowpoke_4400_photodata.bin.
Oak shows 1,000 size + 1,200 pose, x2 = 4,400. That is the most one Slowpoke can give. Roundy's saved photo is also 4,400.

## Inputs in the course (movie frame, 60 per second)
- No R. The stick only aims the one throw and the zoomed shot.
- 4009: A, one apple. It lands near the second Slowpoke's beach and leads it to the spot where it fishes with its tail.
- 4459: C-left. The rest is hands off until
- 4928: hold Z, one smooth aim, 5164: A.
- The 1,200 fishing pose lasts about 100 inputs (1.7 s).
- 4,400 came on one drawn frame (2 inputs) in this ride. Neighbours tested gave 4,300 to 4,380. The aim itself is lenient there: about +-0.015 rad sideways, +-0.04 up and down.
- Not tested on console, by a person, or with extra lag.

## Two Slowpokes in one photo: 4,430 (2026-12-25)
Slowpoke4430.bk2 (author Roundy), slowpoke_4430_bizhawk.mp4, double_4430_photo.png (right half: the far Slowpoke enlarged), slowpoke_4430_photodata.bin.
Oak shows 1,000 + 1,200, x2, +30 for the second Slowpoke = 4,430. Played back from the start: the photo data matches byte for byte. Real inputs, no R. TAS only.

How it works (movie frames, 60 per second):
- 3662 to 5497: 16 apple throws. They lead the first Slowpoke up the hill (about 5836, -4477, facing west) and the second one to a rare fishing spot (about 5498, -2017). An apple that lands in water stops dead there and still attracts Slowpoke within 600 units, so its stop can be set to a fraction of a unit.
- C-left and C-right alternating every 17 inputs almost stops the cart while waiting.
- 5911 and 6124: a pester ball thrown away from both. Its effect draws random numbers, so the far Slowpoke picks another idle animation. It must be in animation 1 at t about 12 to 27, where 4 to 5 pixels show (4 needed for a bonus).
- Hold Z, one smooth aim, 6346: A, near the top of the cart's bob.
- Same ride, one drawn frame earlier gave 4,410, one later 4,390.
- Best aims searched around this ride also topped out at 4,430 (a search, not a proof).
- Not tested on console, by a person, or with extra lag.

Scripts: tools/double/ (te60.pk is the full ride before the zoom, ea60.sh the photos, dbld.py joins the inputs).

Tools: tools/ (BizHawk scripts, bld.py joins the inputs), tools/search/ (simulated searches).
