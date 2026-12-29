#include <math.h>
#include <stdint.h>
#include <string.h>
static unsigned char*R;static uint32_t TREE;
static uint32_t Wd(uint32_t a){unsigned char*p=R+(a&0x7fffff);return (uint32_t)p[0]<<24|p[1]<<16|p[2]<<8|p[3];}
static float Fq(uint32_t a){uint32_t w=Wd(a);float f;memcpy(&f,&w,4);return f;}
void init(unsigned char*r){R=r;TREE=Wd(Wd(0x800E6B30)+4);}
static int gnd(double x,double z,double*h,double*n){double X=x/100,Z=z/100;uint32_t q=TREE,p,c;for(;;){if(Fq(q)*X+Fq(q+4)*Z+Fq(q+8)<=0){p=Wd(q+0x18);c=Wd(q+0x10);}else{p=Wd(q+0x14);c=Wd(q+0xc);}if(p)break;if(!c){*h=0;return -1;}q=c;}
 double a=Fq(p),b=Fq(p+4),d=Fq(p+8),e=Fq(p+12);*h=d?-(a*X+b*Z+e)/d*100:0;double l=sqrt(a*a+b*b+d*d);if(d<0)l=-l;n[0]=a/l;n[1]=d/l;n[2]=b/l;return (Wd(p+16)>>8)&0xffffff;}
int gg(double x,double z,double*o){return gnd(x,z,o,o+1);}
/* simulate: pos, vel; apple=1. out per step x,y,z,flag (1 contact,2 still). returns steps */
int sim(const double*p0,const double*v0,int apple,int nmax,double*out){double p[3],v[3],q[3],h,n[3];memcpy(p,p0,24);memcpy(v,v0,24);memcpy(q,p0,24);
 for(int s=0;s<nmax;s++){int fl=0;int t=gnd(p[0],p[2],&h,n);double d=fabs(p[1]-h);
  if((d>.375&&p[1]<h)||d<=.375){
    if(d>.375){double x1=q[0],y1=q[1],z1=q[2],x2=p[0],y2=p[1],z2=p[2];memcpy(q,p,24);int i=16,k=0;while(i--){p[0]=(x1+x2)/2;p[1]=(y1+y2)/2;p[2]=(z1+z2)/2;t=gnd(p[0],p[2],&h,n);if(fabs(p[1]-h)<=.375){p[1]=h;k=1;break;}if(p[1]<h){x2=p[0];y2=p[1];z2=p[2];}else{x1=p[0];y1=p[1];z1=p[2];}}if(!k)p[1]=h;}
    else memcpy(q,p,24);
    fl=1;p[1]=h+12;double sp=sqrt(v[0]*v[0]+v[1]*v[1]+v[2]*v[2]),u[3]={v[0]/sp,v[1]/sp,v[2]/sp},dt=2*(u[0]*n[0]+u[1]*n[1]+u[2]*n[2]);for(int k=0;k<3;k++)u[k]-=dt*n[k];
    if(!apple||t==0xff4c19||t<0)fl=2;else{sp*=(t==0x7f6633||t==0x7f7f7f||t==0x7f4c00)?.3:0;if(sp<13&&n[1]<.866)sp=13;if(sp<13)fl=2;else for(int k=0;k<3;k++){v[k]=u[k]*sp;p[k]+=v[k]*.5;}}
  }else{memcpy(q,p,24);v[1]-=.6;for(int k=0;k<3;k++)p[k]+=v[k]*.5;}
  out[4*s]=p[0];out[4*s+1]=p[1];out[4*s+2]=p[2];out[4*s+3]=fl;if(fl==2)return s+1;}
 return nmax;}
