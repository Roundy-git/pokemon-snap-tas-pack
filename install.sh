#!/bin/bash
# Run as root: bash install.sh [path to your ROM]. Sets up BizHawk, the photo scorer and the simulator, then scores a known photo (must print 4510).
set -e
D=$(cd "$(dirname "$0")"; pwd); ROM="/mnt/project-files/Pokemon Snap (USA).z64"; SHA=edc7c49cc568c045fe48be0d18011c30f393cbaf
[ "$(id -u)" = 0 ] || { echo "Please run this as root."; exit 1; }
mkdir -p /mnt/project-files
ok(){ [ -f "$1" ] && [ "$(sha1sum < "$1" | cut -c1-40)" = $SHA ]; }
if ! ok "$ROM"; then
  F="$1"
  if [ -z "$F" ]; then # uploads can lose their name, so look for the right size and hash
    while IFS= read -r f; do if ok "$f"; then F="$f"; break; fi; done < <(find /mnt/project-files/ /mnt/user-data "$D" -type f -size 16777216c 2>/dev/null)
  fi
  ok "$F" || { echo "ROM not found, or not the right version. It needs sha1 $SHA (US version, .z64). Run: bash install.sh <path to ROM>"; exit 1; }
  cp "$F" "$ROM"
fi
echo "ROM ok"
command -v xz >/dev/null || { apt-get install -y xz-utils || { apt-get update; apt-get install -y xz-utils; }; } >/dev/null
# unpack the saved shapes once; files you already have are kept, new ones are added
[ -f "$D/snapsim/.unpacked" ] || { tar xJf "$D/snapsim-shapes.tar.xz" --skip-old-files -C "$D"; touch "$D/snapsim/.unpacked"; }
bash "$D/bizhawk/setup.sh"
command -v gcc >/dev/null || apt-get install -y gcc libc6-dev >/dev/null
python3 -c 'import numpy' 2>/dev/null || apt-get install -y python3-numpy >/dev/null
mkdir -p /srv/sim/s; tar c -C "$D/snapsim" --exclude=./cache . | tar x -C /srv/sim/s; bash /srv/sim/s/setup.sh
echo "Saved Pokemon shapes: $(ls "$D/snapsim/cache" | grep -c '^pose_')"
echo "Test photo, must score 4510:"
python3 /srv/bz/score/score.py "$D/snap-tools/meowth_4510_photodata.bin"
