cd /srv/v; gcc -O3 -march=native -I/srv/sim/s -shared -fPIC -w -ffp-contract=off -Wl,-Bsymbolic -fno-builtin-step -DFASTC -o libsqf.so sq.c -lm 
