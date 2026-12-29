#include "/srv/sim/s/cart.c"
void gmap(const Course*C,int b,int n,const float*xz,float*h,unsigned*t){ R=C->ram; for(int i=0;i<n;i++){ Gr g; ground(C,b,xz[2*i],xz[2*i+1],&g); h[i]=g.h; t[i]=g.t; } }
