cd /srv/me; for i in 0 1 2; do timeout 118 python3 tr3.py $i $1 2>&1 & sleep .5; done; wait
