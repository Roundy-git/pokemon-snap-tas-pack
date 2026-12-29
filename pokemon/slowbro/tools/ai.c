#include <math.h>
#include <stdlib.h>
// al: allowed raster; returns trajectory samples every `ev` ticks
static double wr(double a){a=fmod(a,2*M_PI);return a<0?a+2*M_PI:a;}
static unsigned s; static int rr(int n){s=s*0x343FD+0x269EC3;return (int)(((unsigned long long)(s>>16)*n)>>16);}
void sim(const unsigned char*al,int W,int H,double x0,double z0,double st,double X,double Z,double yaw,unsigned seed,int T,int ev,float*out){
  s=seed; int t=0,o=0; int burn=0;
  #define OK(x,z) (al[(int)(((z)-z0)/st+.5)*W+(int)(((x)-x0)/st+.5)])
  #define REC if(t%ev==0){out[2*o]=X;out[2*o+1]=Z;o++;}
  int state=0;
  while(t<T){
    if(state!=3){int d=state==0?132:333; for(int i=0;i<d&&t<T;i++){REC;t++;}}
    else{ double c=rr(300)%3; double ny=c==0?wr(yaw+M_PI/6):c==1?wr(yaw-M_PI/6):wr(yaw+M_PI); double R=5,cx=X+sin(ny)*R,cz=Z+cos(ny)*R,b=wr(ny+M_PI),w=.033/R*1.0; double px=X,pz=Z;
      for(int i=0;i<198&&t<T;i++){ b=wr(b+w); double n2=wr(b+M_PI/2),nx=sin(b)*R+cx,nz=cos(b)*R+cz,dx=nx-px,dz=nz-pz; px=nx;pz=nz; double l=hypot(dx,dz);
        if(!OK(X+dx,Z+dz)||!OK(X+dx/l*1.3,Z+dz/l*1.3)) break;
        X+=dx;Z+=dz; if(X<x0+2||Z<z0+2||X>x0+(W-3)*st||Z>z0+(H-3)*st){ while(t<T){REC;t++;} return; }
        double d=n2-wr(yaw); if(fabs(d)>.1){double sg=(fabs(d)<M_PI)?(d>0?1:-1):(d>0?-1:1); yaw=wr(yaw+sg*.1);} else yaw=n2; REC;t++; } }
    state=rr(4);
  }
}
