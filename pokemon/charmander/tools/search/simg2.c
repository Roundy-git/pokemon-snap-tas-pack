#include <math.h>
#include <string.h>
#include <stdlib.h>
#include <stdint.h>
static unsigned char*R;static uint32_t tree;
static inline uint32_t W_(uint32_t a){a&=0x7fffff;return (uint32_t)R[a]<<24|R[a+1]<<16|R[a+2]<<8|R[a+3];}
static inline float F_(uint32_t a){uint32_t v=W_(a);float f;memcpy(&f,&v,4);return f;}
void init(unsigned char*r,uint32_t t){R=r;tree=t;}
// world coords; returns height, normal, type
typedef struct{float a,b,c;int l,r;}ND;typedef struct{float a,b,d,e;double ha,hb,hc,n[3];int ty,fb;}PLA;
static ND nd_[20000];static int nn_;static PLA pl_[20000];static int np_;static uint32_t pk_[20000];
static int isfb(int t){switch(t){case 0x007F66:case 0x00FF00:case 0x337FB2:case 0x4CCCCC:case 0x7F6633:case 0x7F667F:case 0xFF0000:case 0xFF4C19:case 0xFF7FB2:return 1;}return 0;}
static int plk(uint32_t p){for(int i=1;i<np_;i++)if(pk_[i]==p)return i;int i=np_++;pk_[i]=p;PLA*q=&pl_[i];q->a=F_(p);q->b=F_(p+4);q->d=F_(p+8);q->e=F_(p+12);q->ty=W_(p+16)>>8;double a=q->a,b=q->b,d=q->d,l=sqrt(a*a+b*b+d*d);if(d<0)l=-l;q->n[0]=a/l;q->n[1]=d/l;q->n[2]=b/l;q->ha=d?-a/d:0;q->hb=d?-b/d:0;q->hc=d?-(double)q->e/d*100:0;q->fb=isfb(q->ty&0xffffff);return i;}
static int cvt(uint32_t n){int k=nn_++;nd_[k].a=F_(n);nd_[k].b=F_(n+4);nd_[k].c=F_(n+8);for(int s=0;s<2;s++){uint32_t p=W_(n+(s?0x14:0x18)),c=W_(n+(s?0xc:0x10));int v=p?-plk(p)-1:c?cvt(c):-1;if(s)nd_[k].r=v;else nd_[k].l=v;}return k;}
#define GX0 -8800
#define GZ0 0
#define GN 700
static unsigned short GL_[GN][GN];
static inline int leaf_(float X,float Z){int n=0;for(;;){const ND*q=&nd_[n];n=q->a*X+q->b*Z+q->c<=0?q->l:q->r;if(n<0)return -n-1;}}
void mkgrid(){if(np_)return;np_=1;cvt(tree);for(int i=0;i<GN;i++)for(int j=0;j<GN;j++){int v=0,ok=1;for(int k=0;k<25&&ok;k++){int u=leaf_((GX0+4*(i+(k%5)/4.))/100,(GZ0+4*(j+(k/5)/4.))/100);if(!k)v=u;else if(u!=v)ok=0;}GL_[i][j]=ok?v:0;}}
static inline int leafat(double x,double z){int p=0;if(x>GX0&&z>GZ0&&x<GX0+4*GN&&z<GZ0+4*GN)p=GL_[(int)((x-GX0)*.25)][(int)((z-GZ0)*.25)];return p?p:leaf_(x*.01,z*.01);}
double ground(double x,double z,double*N,int*ty){if(!np_)mkgrid();const PLA*q=&pl_[leafat(x,z)];if(ty)*ty=q->ty;if(N){N[0]=q->n[0];N[1]=q->n[1];N[2]=q->n[2];}return q->ha*x+q->hb*z+q->hc;}
static double mu(int t){switch(t){case 0x7f6633:case 0x7f7f7f:case 0x7f4c00:case 0x4c1900:case 0x4c4c33:case 0x7f667f:case 0xff7fb2:case 0x193333:case 0x331919:return .3;case 0x4c7f00:case 0x996666:case 0xff9919:case 0xb2997f:return .2;}return 0;}
// flight: p,v in; out rest pos, returns steps (neg if killed in lava); path optional; hits[]: spheres to avoid n*4, sets *hs to index of first sphere hit
int fly(double*p,double*v,double*out,int ball,const double*S,int ns,int*hs,double*first){int st=0;double pr[3]={p[0],p[1],p[2]};if(hs)*hs=-1;int f=0;
 for(;st<600;st++){int ty;double N[3],h=ground(p[0],p[2],N,&ty),d=p[1]-h;
  if(d<=.375){if(d<-.375){double a[3],b[3];memcpy(a,pr,24);memcpy(b,p,24);memcpy(pr,p,24);int i=16;while(i--){for(int k=0;k<3;k++)p[k]=(a[k]+b[k])*.5;h=ground(p[0],p[2],N,&ty);if(fabs(p[1]-h)<=.375){p[1]=h;break;}if(p[1]<h)memcpy(b,p,24);else memcpy(a,p,24);}if(i<0)p[1]=h;}
    if(first&&!f){memcpy(first,p,24);first[3]=st;}f=1;if(ball){memcpy(out,p,24);return st;}
    double s=sqrt(v[0]*v[0]+v[1]*v[1]+v[2]*v[2]);double u[3]={v[0]/s,v[1]/s,v[2]/s};double m=mu(ty);if(m==0){memcpy(out,p,24);return -st;}
    double q=2*(u[0]*N[0]+u[1]*N[1]+u[2]*N[2]);s*=m;if(s<13&&N[1]<.866)s=13;if(s<13){p[1]=ground(p[0],p[2],0,0)+12;memcpy(out,p,24);return st;}double nv[3];for(int k=0;k<3;k++)nv[k]=(u[k]-q*N[k])*s;p[1]=ground(p[0],p[2],0,0)+12;
    memcpy(v,nv,24);for(int k=0;k<3;k++)p[k]+=v[k]*.5;continue;}
  memcpy(pr,p,24);
  if(S){double vl=sqrt(v[0]*v[0]+v[1]*v[1]+v[2]*v[2]),sp=vl*.5;for(int i=0;i<ns;i++){double e[3],D=0,f2=0;for(int k=0;k<3;k++){e[k]=S[4*i+k]-p[k];D+=e[k]*e[k];f2+=e[k]*v[k]/vl;}if(f2>0&&S[4*i+3]*S[4*i+3]>=D-f2*f2&&f2-sqrt(S[4*i+3]*S[4*i+3]-D+f2*f2)<sp){if(hs)*hs=i;memcpy(out,p,24);return st;}}}
  v[1]-=.6;for(int k=0;k<3;k++)p[k]+=v[k]*.5;}
 memcpy(out,p,24);return -st;}
