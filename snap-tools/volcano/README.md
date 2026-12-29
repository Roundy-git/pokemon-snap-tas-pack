# Volcano / Arcanine RNG tools
Need the emulator rig from ../README.md in /tmp/w/emu (plus ../emu.py, c2.py, bot.py) and the ROM at /tmp/w/snap.z64.
Copy ../states/*.st to /tmp/w. emu.py here needs a `video` argument that only passes through; the rig hangs with video off.
- `final.py "$(cat r0.json)"`: power-on replay that gives 3 Arcanines. r37 = menus 37 frames later, rm / rp = apple 1 frame early / late.
- `vol.py`: scheduled inputs, logs every RNG draw. `pool.py`: throws at the pools (0,1,2 = spawner list order). `sweep.py`: many pool.py runs, 4 at a time.
- States: lab.st (Oak's lab after boot), v25.st (just before the Moltres egg, draw 189), q109.st (after the egg, draw 2080).
- `odds.py`: rigged-roll tests (force every roll to Arcanine or nothing) that log pool lockouts and hit windows; `od.sh` runs several.
