#!/bin/bash
export HOME=/srv/bz; cd /srv/bz/app; export LD_LIBRARY_PATH="$PWD/dll:$PWD:/usr/lib/x86_64-linux-gnu" MONO_CRASH_NOFILE=1 MONO_WINFORMS_XIM_STYLE=disabled ALSOFT_DRIVERS=null LIBGL_ALWAYS_SOFTWARE=1
cp /srv/bz/config.good /srv/bz/w/vid2.ini
timeout 900 xvfb-run -a -s "-screen 0 1280x960x24" mono EmuHawk.exe --config=/srv/bz/w/vid2.ini --movie=/srv/bz/w/Zubat5120.bk2 --dump-type=ffmpeg --dump-name=/srv/bz/w/zubat5120.mkv --dump-length=7999 --dump-close /srv/bz/w/snap.z64 > /srv/bz/w/vid2.log 2>&1
