# Cave / Zubat tools
Need the rig from ../README.md in /tmp/w/emu, ROM at /tmp/w/snap.z64, states here copied to /tmp/w.
- `cave0.py`: power-on to Cave. `cz.py '{json}'`: ride the course, log Zubat, poke photo flags, dash, freeze the cart (`stall`: [position, frames]).
- `ph.py`: aims at a start-of-course Zubat and photographs it with real inputs. `sp.py`: spawn table for every Cave block. `th.py`: exact trigger positions. `an.py`, `sep.py`: read the logs.
- States: cv24 (course start), b29 (just before the last section loads), b39 (just before the triggers).
