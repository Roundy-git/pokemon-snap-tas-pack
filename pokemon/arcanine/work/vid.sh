#!/bin/bash
export HOME=/srv/bz; cd /srv/bz/app; export LD_LIBRARY_PATH="$PWD/dll:$PWD:/usr/lib/x86_64-linux-gnu" MONO_CRASH_NOFILE=1 MONO_WINFORMS_XIM_STYLE=disabled ALSOFT_DRIVERS=null LIBGL_ALWAYS_SOFTWARE=1
timeout 580 xvfb-run -a -s "-screen 0 1280x960x24" mono EmuHawk.exe --movie=/srv/bz/w/arc.bk2 --dump-type=ffmpeg --dump-name=/srv/bz/w/arc.mkv --dump-length=7105 --dump-close /srv/bz/w/snap.z64 > /srv/bz/w/vidA.log 2>&1
