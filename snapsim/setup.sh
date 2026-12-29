#!/bin/bash
# build the two libraries on this machine (copy the folder to local disk first, e.g. /srv/sim/s)
cd "$(dirname "$0")"; gcc -O3 -march=native -shared -fPIC -w -o rdp.so rdp.c -lm && gcc -O3 -march=native -shared -fPIC -w -ffp-contract=off -o libcart.so cart.c -lm && echo built
