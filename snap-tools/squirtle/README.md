# Squirtle (Valley) tools
Need the emulator rig from ../README.md in /tmp/w/emu, plus these scripts there; val.st, stubv.st, sq0.p in /tmp/w (stubv.st also in run_a/state).
- `many.sh '<json>'` runs sqbot.py (real-input bot from Valley start state val.st). All-5 run: tag any, end 600, "right":[232,262],"autod":[335,540],"gap":24,"focus":[[395,560,"E"]],"mar":{"C":35,"D":30,"E":50}
- geo2.py: cart position (track progress, side lane) and where a hit Squirtle lands. five.py / climb.py: score 5-Squirtle layouts with oraclev.py (Valley scoring state stubv.st; re-scores Roundy's WR photo at 5930).
- Save states need ~90 more frames after the save call or they are cut off.
