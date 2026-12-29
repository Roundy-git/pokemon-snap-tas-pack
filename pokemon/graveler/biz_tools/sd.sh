#!/bin/bash
cp /srv/bz/w/seed.lua /srv/bz/w/seed_$1.lua; chown ubuntu /srv/bz/w/*
su ubuntu -c "BZS=/srv/bz/w/s_$1.lua /srv/bz/go.sh /srv/bz/w/seed_$1.lua $2 /srv/bz/w/fin.bk2"
