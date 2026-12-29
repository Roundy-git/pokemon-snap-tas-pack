#!/bin/bash
# run as root: installs Mono + helpers, unpacks BizHawk to /srv/bz/app, owned by the "ubuntu" user (BizHawk refuses to start quietly as root)
set -e; D=$(cd "$(dirname "$0")"; pwd)
(apt-get install -y mono-complete xvfb libgl1 libopenal1 lua5.4 liblua5.4-0 zstd lsb-release || (apt-get update; apt-get install -y mono-complete xvfb libgl1 libopenal1 lua5.4 liblua5.4-0 zstd lsb-release)) >/tmp/bz_apt.log 2>&1
id ubuntu >/dev/null 2>&1 || useradd -m ubuntu
[ -f "$D/BizHawk-2.10-linux-x64.tar.gz" ] || curl -fL --retry 3 -o "$D/BizHawk-2.10-linux-x64.tar.gz" https://github.com/TASEmulators/BizHawk/releases/download/2.10/BizHawk-2.10-linux-x64.tar.gz
echo "116895c5cd3caf9e3eab293e997028c00146637cb45f47c22962fa140530b03c  $D/BizHawk-2.10-linux-x64.tar.gz" | sha256sum -c
mkdir -p /srv/bz/app /srv/bz/w; tar xzf "$D/BizHawk-2.10-linux-x64.tar.gz" -C /srv/bz/app
cp "$D/go.sh" "$D/tr.py" "$D/mkbk2.py" /srv/bz/; chmod +x /srv/bz/go.sh; cp "$D"/*.lua "$D/NewSnorlax4060.bk2" /srv/bz/w/; cp /srv/bz/w/NewSnorlax4060.bk2 /srv/bz/w/orig.bk2
cp "/mnt/project-files/Pokemon Snap (USA).z64" /srv/bz/w/snap.z64; mkdir -p /srv/bz/score; cp "$D"/score/* /srv/bz/score/; python3 "$D/fast/mkfast.py"   # fast copy + direct photo scoring
chown -R ubuntu /srv/bz; echo ready
