#!/bin/bash
# go.sh <lua> <seconds> [movie]   (run as ubuntu)
export HOME=/srv/bz; cd /srv/bz/app; export LD_LIBRARY_PATH="$PWD/dll:$PWD:/usr/lib/x86_64-linux-gnu" MONO_CRASH_NOFILE=1 MONO_WINFORMS_XIM_STYLE=disabled ALSOFT_DRIVERS=null LIBGL_ALWAYS_SOFTWARE=1
python3 -I -c "import json;json.load(open('config.ini',encoding='utf-8-sig'))" 2>/dev/null || cp config.good config.ini; M=(); [ -n "$3" ] && M=(--movie="$3")
timeout $2 xvfb-run -a -s "-screen 0 1280x960x24" mono EmuHawk.exe --lua="$1" "${M[@]}" /srv/bz/w/snap.z64 > "$1.log" 2>&1
