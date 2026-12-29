gcc -O3 -march=native -shared -fPIC -w -ffp-contract=off -Wl,-Bsymbolic -fno-builtin-step -o /srv/v/libvs.so /srv/v/vs.c -lm
