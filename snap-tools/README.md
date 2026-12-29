> **For reference only.** This older rig is replaced by `bizhawk/score` and `snapsim`. Its save states, `log3.p` and the .fla save file are not in this pack, so `setup_rig.sh` and `check_rig.py` will not run as they are.

# Snap scoring rig
Runs the real US ROM headless and scores any photo with the game's own code (about 35 a second).

- Build (Linux): mupen64plus-core (`make all VULKAN=0 OSD=0 NETPLAY=0`), mupen64plus-rsp-cxd4, angrylion-rdp-plus, all from GitHub; `gcc -shared -fPIC -o inp.so inp.c`. Needs xvfb, SDL2. Scripts expect everything in /tmp/w/emu, save states in run_a/state, log3.p and a 8 MB RAM dump (ram2.bin, taken from mb_3.st) in /tmp/w.
- Roundy's .fla must be 32-bit byte-swapped to load in mupen64plus. Loaded as is, the game treats it as a new save.
- `oracle.py`: `prun([photo bytes])` returns pixel counts and score. Photos are 0x3A0-byte records; Roundy's Meowth is at 0x42c0 in the .fla.
- `stub.st`: state parked in the scoring loop, Beach loaded. Another course needs its own state (open a report photo from that course).
- `bot.py`, `b2.py`, `b3.py`: play the course with real stick and button inputs (hit the Meowth, throw apples).
- `hm.py`: ground map and which ground Pokemon can walk on.
- Photo view is 30 degrees vertical when scored.

## Added 2026-12-24 (Meowth wrap-up)
- play.py / runp.sh / scp.py / xs.py: many real-input attempts from just before the apple throw, then scoring. States: states/meowth_pre_apple_best.st (copy to run_a/state/preB.st).
- ARP_SKIP=1 needs the patched angrylion copy (arp2): skips drawing, about 4x faster, gives identical photos.
- hunt2.py, optc.py, join.py, sens.py: search for the highest possible photo. meowth_4520_simulated_photodata.bin scores 4520.
