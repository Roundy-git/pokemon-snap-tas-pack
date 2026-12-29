gcc -O3 -march=native -ffast-math -fPIC -w -c pe.c -o pe.o && gcc -O2 -march=native -fPIC -w -ffp-contract=off -c pa.c -o pa.o && gcc -shared -o libpa.so pe.o pa.o -lm
