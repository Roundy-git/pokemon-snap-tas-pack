#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#include <string.h>
static uint8_t*M;static uint32_t TREE;static uint32_t W(uint32_t a){uint32_t v;memcpy(&v,M+(a&0x7fffff),4);return __builtin_bswap32(v);}static float Fl(uint32_t a){uint32_t v=W(a);float f;memcpy(&f,&v,4);return f;}
void init(const char*f){M=malloc(8<<20);FILE*h=fopen(f,"rb");fread(M,1,8<<20,h);fclose(h);TREE=W(W(0x800E6B30)+4);}
int ok(double x,double z){float X=x/100,Z=z/100;uint32_t n=TREE,p;for(;;){if(Fl(n)*X+Fl(n+4)*Z+Fl(n+8)<=0){p=W(n+0x18);if(p)break;n=W(n+0x10);}else{p=W(n+0x14);if(p)break;n=W(n+0xc);}if(!n)return 0;}return (W(p+16)>>8)==0x7f4c00;}
static unsigned char*BM;static double bx,bz;static int bw,bh;
void mkbm(double x,double z,int w,int h){bx=x;bz=z;bw=w;bh=h;BM=malloc(w*h);for(int i=0;i<h;i++)for(int j=0;j<w;j++)BM[i*w+j]=ok(x+4*j,z+4*i);}
static inline int okb(double x,double z){int a=(int)((x-bx)*.25+.5),b=(int)((z-bz)*.25+.5);return a>=0&&b>=0&&a<bw&&b<bh&&BM[b*bw+a];}
#define TAU 6.283185307179586
static double wr(double a){a=fmod(a,TAU);return a<0?a+TAU:a;}
// walk for n steps; s={x,z,yaw}; ch 0:+30 1:-30 2:180. returns steps done (blocked early if <n)
int walk(double*s,int ch,int n,double R,double turn){double ny=wr(s[2]+(ch==0?TAU/12:ch==1?-TAU/12:TAU/2)),hs=20*.033,cx=s[0]+sin(ny)*500,cz=s[1]+cos(ny)*500,bd=wr(ny+TAU/2),ts=hs/500,px=s[0],pz=s[1];
 for(int i=0;i<n;i++){bd=wr(bd+ts);double yy=wr(bd+TAU/4),nx=sin(bd)*500+cx,nz=cos(bd)*500+cz,dx=nx-px,dz=nz-pz,l=hypot(dx,dz);px=nx;pz=nz;if(!ok(s[0]+dx,s[1]+dz)||!ok(s[0]+dx/l*R,s[1]+dz/l*R))return i;s[0]+=dx;s[1]+=dz;double c=wr(s[2]),d=yy-c;if(fabs(d)>turn){double g=d>0?1:-1;if(fabs(d)>=TAU/2)g=-g;s[2]=wr(c+g*turn);}else s[2]=yy;}return n;}
static int fw(double*s,int ch,int n,double R,double turn){double ny=wr(s[2]+(ch==0?TAU/12:ch==1?-TAU/12:TAU/2)),hs=20*.033,ts=hs/500,h0=ny-TAU/4;double cx=s[0]+sin(ny)*500,cz=s[1]+cos(ny)*500,b0=ny+TAU/2;double x=s[0],z=s[1];int i;double h=h0;
 for(i=0;i<n;i+=6){int k=i+6<n?i+6:n;double b=b0+ts*k;h=b+TAU/4;double X=cx+500*sin(b),Z=cz+500*cos(b);if(!okb(X,Z)||!okb(X+R*sin(h),Z+R*cos(h)))break;x=X;z=Z;}
 if(i>n)i=n;s[0]=x;s[1]=z;if(i*turn>=2.1)s[2]=wr(h);else{double d=wr(h-s[2]);if(d>TAU/2)d-=TAU;double m=i*turn;if(fabs(d)>m)d=d>0?m:-m;s[2]=wr(s[2]+d);}return i;}
// DP: grid GS, NY yaw bins. cost V to reach goal set (distance<=rad of tx,tz). V float[w*h*NY]
static float*V;static int gw,gh,ny;static double x0,z0,gs;static int seglen;static double RR,TT_;static int IDL;
static int ix(double x,double z,double y){int a=lround((x-x0)/gs),b=lround((z-z0)/gs),c=((int)lround(y/TAU*ny))%ny;if(a<0||b<0||a>=gw||b>=gh)return -1;return (b*gw+a)*ny+c;}
double val(const double*s);
double q(const double*s,int act){double t[3]={s[0],s[1],s[2]};int i;double c;if(act<0){double m=1e6;if(val(s)==0)return IDL;for(int k=0;k<3;k++){double v=q(s,k);if(v<m)m=v;}return IDL+m;}else{int n=walk(t,act,seglen,RR,TT_);c=n;if(n<seglen)c+=IDL;}i=ix(t[0],t[1],t[2]);return i<0?1e6:c+V[i];}
typedef struct{int n;float c;}T4;static double GYW=0,GTO=99;void setyaw(double a,double b){GYW=a;GTO=b;}
void dp(double x_0,double z_0,int w,int h,double g,int nyaw,double tx,double tz,double rad,int seg,double R,double turn,int idl,int iters){x0=x_0;z0=z_0;gw=w;gh=h;gs=g;ny=nyaw;seglen=seg;RR=R;TT_=turn;IDL=idl;int N=w*h*ny;V=malloc(4*N);T4*tr=malloc(sizeof(T4)*N*3);char*st=calloc(N,1);
 mkbm(x0-300,z0-300,(int)((w*g+600)/4),(int)((h*g+600)/4));
#pragma omp parallel for schedule(dynamic,4)
 for(int b=0;b<h;b++)for(int a=0;a<w;a++){double x=x0+a*g,z=z0+b*g;int o=ok(x,z);for(int c=0;c<ny;c++){int i=(b*w+a)*ny+c;double d=hypot(x-tx,z-tz);{double e=wr(c*TAU/ny-GYW);if(e>TAU/2)e=TAU-e;int G=d<=rad&&e<=GTO;V[i]=o&&G?0:1e5;st[i]=o?(G?2:1):0;}if(st[i]==1)for(int k=0;k<3;k++){double s[3]={x,z,c*TAU/ny};int n=fw(s,k,seg,R,turn);tr[3*i+k].n=ix(s[0],s[1],s[2]);tr[3*i+k].c=n+(n<seg?idl:0);}}}
 for(int it=0;it<iters;it++){int ch=0;for(int i=0;i<N;i++)if(st[i]==1)for(int k=0;k<3;k++){T4*t=tr+3*i+k;if(t->n<0||t->n==i)continue;float v=t->c+V[t->n];if(v<V[i]-.01f){V[i]=v;ch++;}}if(!ch)break;}free(tr);free(st);}
double vt(const double*s){if(val(s)==0)return 0;double m=1e6;for(int k=0;k<3;k++){double v=q(s,k);if(v<m)m=v;}return m;}
int savev(const char*f){FILE*h=fopen(f,"wb");fwrite(V,4,(size_t)gw*gh*ny,h);fclose(h);return 0;}
int loadv(const char*f,double x_0,double z_0,int w,int h_,double g,int nyaw,int seg,double R,double turn,int idl){x0=x_0;z0=z_0;gw=w;gh=h_;gs=g;ny=nyaw;seglen=seg;RR=R;TT_=turn;IDL=idl;V=malloc(4ul*w*h_*nyaw);FILE*h=fopen(f,"rb");int k=fread(V,4,(size_t)w*h_*nyaw,h);fclose(h);return k;}
double val(const double*s){int i=ix(s[0],s[1],s[2]);return i<0?1e6:V[i];}
void*cur(void){return V;}void setv(void*v){V=v;}
