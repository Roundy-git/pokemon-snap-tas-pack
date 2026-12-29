cd /tmp/w/bz; for i in 1 2 3; do [ -f q$i.json ] && timeout 175 python3 sm.py q$i "$(cat q$i.json)" ${1:-90} & sleep 1; done; wait
