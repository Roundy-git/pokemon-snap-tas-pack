# $1 name  $2 stopframe
mkdir -p /srv/bz/w/c_$1; sed "s#/srv/bz/w/cfg.lua#/srv/bz/w/c_$1/cfg.lua#" /mnt/project-files/bizhawk/probe.lua > /srv/bz/w/c_$1/probe.lua
echo "return {out='/srv/bz/w/c_$1/o.csv',stop=$2}" > /srv/bz/w/c_$1/cfg.lua; chown -R ubuntu /srv/bz/w/c_$1 /srv/bz/w/$1.bk2
su ubuntu -c "/srv/bz/go.sh /srv/bz/w/c_$1/probe.lua ${3:-110} /srv/bz/w/$1.bk2"
