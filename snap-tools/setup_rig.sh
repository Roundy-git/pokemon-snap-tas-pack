#!/bin/bash
# run as root: builds the scoring rig in /tmp/w/emu from the files next to this script (about 3 minutes). Then: python3 check_rig.py
set -e; D=$(cd "$(dirname "$0")"; pwd); W=/tmp/w; E=$W/emu; ROM=${ROM:-/mnt/project-files/Pokemon Snap (USA).z64}
P="build-essential cmake libsdl2-dev libpng-dev libfreetype6-dev zlib1g-dev nasm xvfb python3-numpy python3-pil git"
apt-get install -y $P >/tmp/rig_apt.log 2>&1 || (apt-get update; apt-get install -y $P) >/tmp/rig_apt.log 2>&1
mkdir -p $E/run_a/state $E/run/data; cd $E
get(){ [ -d $2 ] || { git init -q $2; git -C $2 fetch -q --depth 1 https://github.com/$1/$2 $3; git -C $2 checkout -q FETCH_HEAD; }; }
get mupen64plus mupen64plus-core eb403312affbf1e17ad3338367e9a998b2dc90a0
get mupen64plus mupen64plus-rsp-cxd4 2a4a30094fdb9f593157cfec978c6560212752fd
get ata4 angrylion-rdp-plus 9c8b9ed3e7d7f00dff8bc872ccdd3fba1a3673fc
[ -d arp2 ] || { mkdir arp2; git -C angrylion-rdp-plus archive HEAD | tar x -C arp2; patch -s -p1 -d arp2 < "$D/../diglett/tools/arp2_skip.patch"; } # used with ARP_SKIP=1: skips drawing, ~4x faster
make -C mupen64plus-core/projects/unix all VULKAN=0 OSD=0 NETPLAY=0 -j4 >/tmp/rig_core.log 2>&1
make -C mupen64plus-rsp-cxd4/projects/unix all APIDIR=$E/mupen64plus-core/src/api >/tmp/rig_rsp.log 2>&1
for a in angrylion-rdp-plus arp2; do (cmake -S $a -B $a/b -DCMAKE_BUILD_TYPE=Release && cmake --build $a/b -j4) >/tmp/rig_$a.log 2>&1; done
cp "$D/inp.c" "$D/volcano/manip/nullv.c" "$D/../lapras/tools/nullrsp.c" .
for n in inp nullv nullrsp; do gcc -O2 -w -shared -fPIC -o $n.so $n.c; done
cp "$D/emu.py" "$D/oracle.py" "$D/../graveler/tools/oraclev.py" "$D/../lapras/tools/emun.py" .
cp "$D"/states/*.st "$D"/../graveler/tools/*.st run_a/state/
cp "$D/roundy_save.fla" "$D/log3.p" $W/; cp "$ROM" $W/snap.z64
echo "rig ready in $E"
