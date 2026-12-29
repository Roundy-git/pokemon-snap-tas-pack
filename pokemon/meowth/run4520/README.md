# Meowth 4520 with real button inputs (emulator, scripted)

One unbroken run from a save state just before Meowth 2 loads. Only button and stick inputs, nothing moved in memory. The photo was scored by the game's own code: (1000 + 1200) x 2 + 120. Background Meowth 15 clear of 27 pixels. Replayed four more times, 4520 every time. Not done by a person or on console.

Files: meowth_4520_full_run.mp4, inputs_per_frame.csv (one row per drawn frame), run.p and q.json (for snap-tools/full.py).

## Buttons (drawn frame 0 = Meowth 2 loads)
R held 0-94, B 29, C-right 163, C-left 176, C-right 187, C-left 199, A (apple) 219, C-right 235, C-left 248, stick turn from about 260, C-down (flute) 292, Z 297, A (photo) 314.

## State at the photo
Cart (-2118.04, 354.68, 791.44). Front Meowth (-1892.3, 261.4, 743.5), facing 5.054, dance time 44.0. Background Meowth idle time 1.92.

## How forgiving it is
Re-aimed 260 times per case at that exact moment. Aim off by about 0.05 scoring pixels (0.03 degrees): 4520 in 1.2%, 4510+ in 2.3%, 4490+ in 12%. Off by 0.15 or more: no 4500+.

## What raises the odds (about 150 full runs with human-sized errors, each end state re-aimed about 60 times)
- Let go of R around progress 278-284 (../let_go_of_dash_new.png or slightly before): 12 of 6,722 re-aimed photos were 4490+. The later spot in ../let_go_of_dash_here.png: 0 of 2,262.
- Front Meowth must face the camera before the flute: about 0.8 s from when it stops running. Earlier flutes often leave it sideways and cost 100+ points.
- Front Meowth stopping at z 736-752, cart x -2121 to -2113, background idle 2-9.
