gcc -O3 -march=native -shared -fPIC -w -ffp-contract=off -Wl,-Bsymbolic -fno-builtin-step -o /srv/gw/libds.so /srv/gw/ds.c -lm
sed 's#"/srv/sim/s/cart.c"#"cartf.c"#' ds.c > dsf.c; sed 's#"ds.c"#"dsf.c"#' an.c > anf.c
gcc -O3 -march=native -shared -fPIC -w -ffp-contract=off -Wl,-Bsymbolic -fno-builtin-step -o /srv/gw/liban.so /srv/gw/anf.c -lm
