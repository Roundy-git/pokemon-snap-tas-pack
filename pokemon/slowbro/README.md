# Slowbro (River): roaming glitch and score ceiling (2026-12-25)
WR 4,900 (nicovideo sm36816978: size 1000, pose 1300, x2, same 300), Roundy 4,890 (same 290). Glitch video: youtube fyppkN83E1w.
- slowbro_roam_map.png: walkable ground, spawn spots, walks.
- slowbro_4950_simulated_photodata.bin: a simulated photo (objects placed, not a real run) that the game's scorer gives 4,950.
- tools/: op.py/op1.py photo search, rb.py what each change does to the score, ai.c/ai.py walk simulation, b2.py/b3.py BizHawk walks (Slowpoke moved by memory write, cart held by memory write).

## 4,970 in BizHawk (2026-12-25)
Slowbro4970.bk2: full playback from reset checked, Oak shows 1000 / 1300 / x2 / 370 = 4970. Built from Icy's Slowbro4910.bk2 (same inputs to frame 4,199). 
Changes: flute and stick part around 4,224-4,257 removed; 12 frames of stick-down before the C-right, then an apple at 4,231 (mid camera swing) that hits the back Slowbro and lands behind it, so it turns to yaw 4.07 and stays; front apple moved to 4,284; one wait of 46 frames; apples at 4,554 / 4,599 / 4,658 re-aimed; one smooth zoomed aim push (4,834-4,860); photo at 4,888 instead of 4,908.
Why the time matters: the cart bobs with a 240-frame period (eye height 85 to 115). Near 4,880 it is at the top; 36 frames later the front Slowbro and hill hide the back one.
Luck: after eating the back Slowbro looks around for 333 inputs, then picks 1 of 4 actions; it must pick the stretch (animation 6, time ~24 at the photo).
Tools: tools/n1.py (route builder and runner), n12/n14.py (apple searches), g5.py (photos), lat.py (aim lattice with the real scoring code), mkf.py (BK2), fin.py (full check). Aim: 4,960-4,970 patch about 7 stick units high.
