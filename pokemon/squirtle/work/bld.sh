cd /srv/v; gcc -O3 -march=native -I/srv/sim/s -shared -fPIC -w -ffp-contract=off -Wl,-Bsymbolic -fno-builtin-step -o libsq.so.t sq.c -lm && mv libsq.so.t libsq.so
