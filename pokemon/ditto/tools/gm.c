#include "/srv/sim/s/cart.c"
static int badg(int t){ switch(t){case 0x007F66:case 0x00FF00:case 0x337FB2:case 0x4CCCCC:case 0x7F6633:case 0x7F667F:case 0xFF0000:case 0xFF4C19:case 0xFF7FB2:return 1;} return 0; }
void gmap(const Course*C,int b,float x0,float z0,float st,int nx,int nz,float*h,int*t){ R=C->ram; for(int j=0;j<nz;j++)for(int i=0;i<nx;i++){ Gr g; ground(C,b,x0+i*st,z0+j*st,&g); h[j*nx+i]=g.h; t[j*nx+i]=g.t|(badg(g.t)<<30);} }
void wpos(const Course*C,int b,float*o){ for(int k=0;k<3;k++)o[k]=C->b[b].wp[k]; }
