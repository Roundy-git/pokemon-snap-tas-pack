#!/bin/bash
# go.sh <lua> <seconds> [movie]   (run as ubuntu)
export HOME=/srv/bz; cd /srv/bz/app; export LD_LIBRARY_PATH="$PWD/dll:$PWD:/usr/lib/x86_64-linux-gnu" MONO_CRASH_NOFILE=1 MONO_WINFORMS_XIM_STYLE=disabled ALSOFT_DRIVERS=null LIBGL_ALWAYS_SOFTWARE=1
M=(); [ -n "$3" ] && M=(--movie="$3")
timeout 900 xvfb-run -a -s "-screen 0 1280x960x24" mono EmuHawk.exe --lua=/srv/bz/w/nfin.lua --movie=/srv/bz/w/Slowpoke4540.bk2 --dump-type=ffmpeg --dump-name=/srv/bz/w/n4540.mkv --dump-length=9204 /srv/bz/w/snap.z64 > /srv/bz/w/dump.log 2>&1
