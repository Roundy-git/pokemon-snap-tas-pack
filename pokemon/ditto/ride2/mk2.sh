gcc -O3 -march=native -shared -fPIC -w -ffp-contract=off -Wl,-Bsymbolic -fno-builtin-step -o /srv/dt/lx.so /srv/dt/an2x.c -lm && mv /srv/dt/lx.so /srv/dt/liban2x.so
