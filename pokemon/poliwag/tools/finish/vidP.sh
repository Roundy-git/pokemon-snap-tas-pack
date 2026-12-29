#!/bin/bash
export HOME=/srv/bz; cd /srv/bz/app; export LD_LIBRARY_PATH="$PWD/dll:$PWD:/usr/lib/x86_64-linux-gnu" MONO_CRASH_NOFILE=1 MONO_WINFORMS_XIM_STYLE=disabled ALSOFT_DRIVERS=null LIBGL_ALWAYS_SOFTWARE=1
timeout 900 xvfb-run -a -s "-screen 0 1280x960x24" mono EmuHawk.exe --movie=/srv/bz/w/Poliwag5930.bk2 --dump-type=ffmpeg --dump-name=/srv/bz/w/poli.mkv --dump-length=4950 --dump-close /srv/bz/w/snap.z64 > /srv/bz/w/vidP.log 2>&1
