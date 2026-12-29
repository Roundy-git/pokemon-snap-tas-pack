#!/bin/bash
# go.sh <lua> <seconds> [movie]   (run as ubuntu). BZAPP=/srv/bz/fast picks the fast copy
export HOME=/srv/bz; cd "${BZAPP:-/srv/bz/app}"; export LD_LIBRARY_PATH="$PWD/dll:$PWD:/usr/lib/x86_64-linux-gnu" MONO_CRASH_NOFILE=1 MONO_WINFORMS_XIM_STYLE=disabled ALSOFT_DRIVERS=null LIBGL_ALWAYS_SOFTWARE=1
M=(); [ -n "$3" ] && M=(--movie="$3")
timeout $2 xvfb-run -a -s "-screen 0 1280x960x24" mono EmuHawk.exe --lua="$1" "${M[@]}" /srv/bz/w/snap.z64 > "$1.log" 2>&1
