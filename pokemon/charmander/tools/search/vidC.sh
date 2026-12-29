#!/bin/bash
export HOME=/srv/bz; cd /srv/bz/app; export LD_LIBRARY_PATH="$PWD/dll:$PWD:/usr/lib/x86_64-linux-gnu" MONO_CRASH_NOFILE=1 MONO_WINFORMS_XIM_STYLE=disabled ALSOFT_DRIVERS=null LIBGL_ALWAYS_SOFTWARE=1
cp /srv/bz/config.good /srv/bz/w/vidC.ini
timeout 1500 xvfb-run -a -s "-screen 0 1280x960x24" mono EmuHawk.exe --config=/srv/bz/w/vidC.ini --movie=/srv/bz/w/Charmander6590.bk2 --dump-type=ffmpeg --dump-name=/srv/bz/w/charmander6590.mkv --dump-length=10064 --dump-close /srv/bz/w/snap.z64 > /srv/bz/w/vidC.log 2>&1
