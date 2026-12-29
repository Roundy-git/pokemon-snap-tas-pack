cd /tmp/w/emu; for c in "$@"; do t=$(echo "$c"|sed 's/.*"tag":"\([^"]*\)".*/\1/'); (timeout 80 xvfb-run -a python3 b6.py "$c" 2>&1 | grep -v ^LOG > /tmp/w/b6_$t.txt) & sleep .4; done; wait
