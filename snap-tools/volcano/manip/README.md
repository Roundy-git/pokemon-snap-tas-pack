# First-pool Arcanine manip (2026-12-24, emulator only)
- Frames are "v25-local" (load states/v25.st, 1 frame = 1/30 s). Frame 0 = 1824 frames after the course's first draw.
- NULLV=1 uses nullv.so (built from nullv.c), a video plugin that draws nothing. About 10x faster, no screenshots.
- man.py d: hands off, apple at frame d, logs the draw index per frame (n<d>.np). manL.py: same with CountPerOp 3 (lag, L<d>.np).
- rk.py n L: ranks egg frame and landing frame pairs. rk2.py: pairs good in both.
- Roll rule for the first pool: with draw index i when the ball lands, c = draw(i+1)*3>>16; the pool roll is draw(i+1+q), q = 1, 4, 6 for c = 0, 1, 2. Matched 588 of 600 throws.
- full.py: whole attempt with human-like noise and lag (cpo). hn2.py: first pool only. tri.py + tally.py: all three pools.
- Paths inside point to /tmp/w; adjust before use.
