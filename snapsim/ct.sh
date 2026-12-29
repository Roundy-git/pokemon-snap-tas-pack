cd /srv/sim/s; gcc -O2 -march=native -shared -fPIC -w -ffp-contract=off -o libcart.so cart.c -lm || exit 1
for i in "river beach volcano" "cave tunnel valley" "river2 cave2 volcano2" "river3 cave3 beach2"; do timeout 100 python3 tcart.py $i 2>&1 | cut -c1-${1:-600} & done; wait
