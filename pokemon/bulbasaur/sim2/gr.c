#include "/srv/sim/s/cart.c"
static int badg(int t){ switch(t){case 0x007F66:case 0x00FF00:case 0x337FB2:case 0x4CCCCC:case 0x7F6633:case 0x7F667F:case 0xFF0000:case 0xFF4C19:case 0xFF7FB2:return 1;} return 0; }
int grd(const Course*C,int b,float x,float z,float*h){ R=C->ram; Gr g; ground(C,b,x,z,&g); *h=g.h; return badg(g.t); }
