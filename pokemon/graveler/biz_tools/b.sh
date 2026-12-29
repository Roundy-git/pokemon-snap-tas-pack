#!/bin/bash
# b.sh tag seconds : runs w/c_<tag>.lua
cp /srv/bz/w/bot.lua /srv/bz/w/bot_$1.lua; chown ubuntu /srv/bz/w/*.lua
su ubuntu -c "BZB=/srv/bz/w/c_$1.lua /srv/bz/go.sh /srv/bz/w/bot_$1.lua $2 /srv/bz/w/orig.bk2"
