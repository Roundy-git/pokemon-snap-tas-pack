#include "rast_bf.c"
#include <stdio.h>
#include "it.c"
#include <time.h>
static double RL[4096][5]; static int NR; static double QM;
void setrail(const double*r,int n,double qm){NR=n;QM=qm;memcpy(RL,r,n*40);}
static void rail(double q,double lat,double*x,double*z){double f=q/QM*(NR-1);if(f<0)f=0;if(f>NR-1.001)f=NR-1.001;int i=f;f-=i;double a[4];for(int k=0;k<4;k++)a[k]=RL[i][k+1]*(1-f)+RL[i+1][k+1]*f;*x=a[0]+(a[2]-a[0])*lat;*z=a[1]+(a[3]-a[1])*lat;}
void railp(double q,double lat,double*o){rail(q,lat,o,o+1);}
static int IDT[10][400]; void setid(int a,int t,int i){IDT[a][t]=i;}
static double CY[1024][3]; void setcen(const double*c,int n){memcpy(CY,c,n*24);} // animated root offset (local)
static const int LEN[10]={120,320,50,80,80,80,70,20,142,176};
// v: 0 q,1 lat,2 eyey,3 yaw,4 pit, then 3x (x,z,yaw,anim,t)
#define NV 22
static int AP1=0;static double DMAX=150,YT=.05;void setap(int m,double d,double yt){AP1=m;DMAX=d;YT=yt;} // mask of mons that must face the shared apple (v20,v21)
static uint64_t S; static double rnd(){S^=S<<13;S^=S>>7;S^=S<<17;return (S>>11)*(1./9007199254740992.);}
static double gau(){return sqrt(-2*log(rnd()+1e-300))*cos(6.283185307*rnd());}
static int D3=0;void setd3(int x){D3=x;}
static double SEP=180,CAM=100; static unsigned AM=0x3ff,MM=1<<9; static double T0=0,T1=176; void setcfg(double sep,double cam,int am,int mm,double t0,double t1){SEP=sep;CAM=cam;AM=am;MM=mm;T0=t0;T1=t1;}
static double QLO=0,QHI=2.9,PLO=-.45,PHI=.785; void setq(double a,double b,double c,double d){QLO=a;QHI=b;PLO=c;PHI=d;}
static int bad(int t){switch(t){case 0x007F66:case 0x00FF00:case 0x337FB2:case 0x4CCCCC:case 0x7F6633:case 0x7F667F:case 0xFF0000:case 0xFF4C19:case 0xFF7FB2:return 1;}return t<0;}
static V3 *TA; static unsigned char*TCA; static int TNA; static V3 *TB; static unsigned char*TCB; static double CX=1e9,CZ=1e9;
void setterr(const float*p,int n,const unsigned char*c){TA=malloc(n*36);memcpy(TA,p,n*36);TCA=malloc(n);memcpy(TCA,c,n);TNA=n;TB=malloc(n*36);TCB=malloc(n);}
static void near_(double x,double z){ if(hypot(x-CX,z-CZ)<150)return; CX=x;CZ=z;int m=0; for(int i=0;i<TNA;i++){double a=1e9,b=-1e9,c=1e9,d=-1e9;for(int k=0;k<3;k++){float*p=TA[3*i+k];if(p[0]<a)a=p[0];if(p[0]>b)b=p[0];if(p[2]<c)c=p[2];if(p[2]>d)d=p[2];} double dx=x<a?a-x:x>b?x-b:0,dz=z<c?c-z:z>d?z-d:0; if(hypot(dx,dz)<1100){memcpy(TB[3*m],TA[3*i],36);TCB[m]=TCA[i];m++;}} sett((float*)TB,m,TCB);}
int geo(const double*v,double*E,double*D,int*st){
  double x,z; rail(v[0],v[1],&x,&z);E[0]=x;E[1]=v[2];E[2]=z;
  if(v[0]<QLO||v[0]>QHI||v[1]<0||v[1]>1||v[2]<85.2||v[2]>114.8||v[4]>PHI||v[4]<PLO)return 1;
  double c[3][3];
  for(int j=0;j<3;j++){const double*w=v+5+5*j;int a=w[3];if(a<0||a>9||!((j?AM:MM)>>a&1))return 2;if(w[4]<0||w[4]>LEN[a]-1)return 3;if(!j&&(w[4]<T0||w[4]>T1))return 3;
    double h,n[3];int t=gnd(w[0],w[1],&h,n);if(bad(t))return 4;
    double yw_=w[2];if(AP1>>j&1){double ax=v[20]-w[0],az=v[21]-w[1],dd=hypot(ax,az);if(dd<66||dd>DMAX)return 7;yw_=atan2(ax,az);}int ti=(int)(w[4]+.5);if(a==1)ti&=~1;st[j]=IDT[a][ti];D[4*j]=w[0];D[4*j+1]=h;D[4*j+2]=w[1];D[4*j+3]=yw_;
    double*o=CY[st[j]];double s=sin(yw_),k=cos(yw_);c[j][0]=w[0]+o[0]*k+(o[2]+2.5)*s;c[j][1]=h+44+o[1];c[j][2]=w[1]-o[0]*s+(o[2]+2.5)*k;
    if(sqrt(pow(c[j][0]-x,2)+pow(c[j][1]-v[2],2)+pow(c[j][2]-z,2))<CAM)return 5;
    for(int i=0;i<j;i++)if(D3?sqrt(pow(c[i][0]-c[j][0],2)+pow(c[i][1]-c[j][1],2)+pow(c[i][2]-c[j][2],2))<SEP-1e-6:hypot(D[4*i]-w[0],D[4*i+2]-w[1])<SEP-1e-6)return 6;}
  return 0;}
int why(const double*v){double E[3],D[12];int st[3];return geo(v,E,D,st);}
void yaws(const double*v,double*o){double E[3],D[12];int st[3];geo(v,E,D,st);for(int j=0;j<3;j++)o[j]=D[4*j+3];}
double score(const double*v,int*o,int g){double E[3],D[12];int st[3];if(geo(v,E,D,st))return -1;near_(E[0],E[2]);
  eval2(E,v[3],v[4],3,st,D,o,0);
  double f[3],pt[3];int bc=0;double s=0;
  for(int i=0;i<3;i++){int*q=o+5*i;double tot=q[1]?(double)(q[0]*q[2]/q[1]):q[0]*4.;int cl=q[3];f[i]=cl>=4?200+800.*((cl>768?768:cl)-4)/764:0;pt[i]=tot>0?fmin(1,cl/tot):0;}
  if(!o[4]||pt[0]<.6){for(int i=0;i<3;i++)s+=f[i]*pt[i]*.4;return s;}
  for(int i=1;i<3;i++)if(o[5*i+4]&&o[5*i+3]>=o[3]*.0+0&&o[5*i+4]>o[4])bc=1;
  s=2*(f[0]*pt[0]+1200);if(bc)s-=600;for(int i=1;i<3;i++)s+=f[i]*pt[i];return s;}
double anneal(uint64_t seed,double secs,double*best,const double*init,double TH){
  S=seed*0x9E3779B97F4A7C15ull+88172645463325252ull;for(int i=0;i<9;i++)rnd();double v[NV],w[NV],cur=-1,bs=-1;int o[15];clock_t t0=clock();
  if(init){memcpy(v,init,sizeof v);cur=score(v,o,0);}
  while(cur<0||(!init&&cur<250)){if((clock()-t0)>secs*.5*CLOCKS_PER_SEC)return -1;
    v[0]=QLO+(QHI-QLO)*rnd();v[1]=rnd();v[2]=86+28*rnd();v[3]=6.2832*rnd();v[4]=-.15+.5*rnd();double x,z;rail(v[0],v[1],&x,&z);
    for(int j=0;j<3;j++){double*p=v+5+5*j;double r=200+350*rnd(),a=v[3]+.35*gau();p[0]=x+r*sin(a);p[1]=z+r*cos(a);p[2]=6.2832*rnd();unsigned m=j?AM:MM;do p[3]=(int)(10*rnd());while(!(m>>(int)p[3]&1));p[4]=(LEN[(int)p[3]]-1)*rnd();}
    if(AP1){double y=6.2832*rnd(),ax=x+430*sin(v[3]),az=z+430*cos(v[3]);v[20]=ax;v[21]=az;double rr=112+15*rnd();for(int j=0;j<3;j++)if(AP1>>j&1){double a=y+j*2.0944+.1*gau();v[5+5*j]=ax+rr*sin(a);v[6+5*j]=az+rr*cos(a);}}cur=score(v,o,0);}
  bs=cur;memcpy(best,v,sizeof v);double t;
  while((t=(double)(clock()-t0)/CLOCKS_PER_SEC/secs)<1){double T=TH*pow(.015,t);
   for(int k=0;k<20;k++){memcpy(w,v,sizeof v);double sc=pow(10,-1.7*rnd());int m=1+(int)(3*rnd());
    while(m--){int i=(int)(8*rnd());
      if(i<2){double x0,z0,x1,z1;w[0]+=.05*sc*gau();w[1]+=.25*sc*gau();if(rnd()<.6){rail(v[0],v[1],&x0,&z0);rail(w[0],w[1],&x1,&z1);if(rnd()<.5){for(int j=0;j<3;j++){w[5+5*j]+=x1-x0;w[6+5*j]+=z1-z0;}w[20]+=x1-x0;w[21]+=z1-z0;}else w[3]+=atan2(w[5]-x1,w[6]-z1)-atan2(w[5]-x0,w[6]-z0);}}
      else if(i==2)w[2]+=8*sc*gau();else if(i==4&&AP1){if(rnd()<.5){w[20]+=40*sc*gau();w[21]+=40*sc*gau();}else{double A=sc*gau(),cc=cos(A),ss=sin(A);if(rnd()<.3){double dx=60*sc*gau(),dz=60*sc*gau();w[20]+=dx;w[21]+=dz;for(int j=0;j<3;j++){w[5+5*j]+=dx;w[6+5*j]+=dz;}}else for(int j=0;j<3;j++){double a=w[5+5*j]-w[20],b=w[6+5*j]-w[21];w[5+5*j]=w[20]+a*cc+b*ss;w[6+5*j]=w[21]-a*ss+b*cc;}}}else if(i==3){w[3]+=.1*sc*gau();w[4]+=.08*sc*gau();}
      else{int j=(int)(3*rnd());double*p=w+5+5*j;double u=rnd();if(u<.45){p[0]+=60*sc*gau();p[1]+=60*sc*gau();}else if(u<.7)p[2]+=rnd()<.2?6.28*rnd():.6*sc*gau();else if(u<.9)p[4]+=20*sc*gau();else{unsigned mk=j?AM:MM;do p[3]=(int)(10*rnd());while(!(mk>>(int)p[3]&1));p[4]=(LEN[(int)p[3]]-1)*rnd();}}
    }
    double s=score(w,o,0);if(s<0)continue;if(s>=cur||rnd()<exp((s-cur)/T)){memcpy(v,w,sizeof v);cur=s;if(s>bs){bs=s;memcpy(best,v,sizeof v);}}}}
  return bs;}
/* camera only: v holds mons (sections 5..19) and eye y; q in [a,b], lat in [c,d] */
double camopt(uint64_t seed,double*v,double a,double b,double c,double d,double ylo,double yhi,int n0,int n1,double*best){
  S=seed*0x9E3779B97F4A7C15ull+88172645463325252ull;for(int i=0;i<9;i++)rnd();int o[15];double bs=-1,w[NV];
  int sm=MM,sa=AM,ap=AP1;double ss=SEP,q0=QLO,q1=QHI;AP1=0;SEP=100;MM=AM=0x3ff;QLO=a-1e-9;QHI=b+1e-9;
  for(int k=0;k<n0;k++){memcpy(w,v,sizeof w);w[0]=a+(b-a)*rnd();w[1]=c+(d-c)*rnd();w[2]=ylo+(yhi-ylo)*rnd();double x,z;rail(w[0],w[1],&x,&z);
    double D=hypot(w[5]-x,w[6]-z);w[3]=atan2(w[5]-x,w[6]-z)+.12*(2*rnd()-1);double h,nn[3];gnd(w[5],w[6],&h,nn);w[4]=atan2(h+60-w[2],D)+.12*(2*rnd()-1);
    double s=score(w,o,0);if(s>bs){bs=s;memcpy(best,w,sizeof w);}}
  if(bs>0)for(int k=0;k<n1;k++){double sc=pow(10,-2.2*rnd());memcpy(w,best,sizeof w);int m=1+(int)(3*rnd());
    while(m--){int i=(int)(5*rnd());if(i==0){double x0,z0,x1,z1;rail(w[0],w[1],&x0,&z0);if(rnd()<.6)w[0]+=.05*sc*gau();else w[1]+=.3*sc*gau();if(w[0]<a)w[0]=a;if(w[0]>b)w[0]=b;if(w[1]<c)w[1]=c;if(w[1]>d)w[1]=d;rail(w[0],w[1],&x1,&z1);w[3]+=atan2(w[5]-x1,w[6]-z1)-atan2(w[5]-x0,w[6]-z0);}
      else if(i==1){w[2]+=5*sc*gau();if(w[2]<ylo)w[2]=ylo;if(w[2]>yhi)w[2]=yhi;}else if(i<4)w[3]+=.08*sc*gau();else w[4]+=.08*sc*gau();}
    double s=score(w,o,0);if(s>bs){bs=s;memcpy(best,w,sizeof w);}}
  MM=sm;AM=sa;AP1=ap;SEP=ss;QLO=q0;QHI=q1;return bs;}
#include "ey.h"
/* crowd: st 0 idle 1 run 2 eat; tn 1 = final turn */
typedef struct{double x,z,y,yaw,at;int st,tn;double ty;double ax,az,ah;int lf;} CR;
#define SC_ .1
static double wp(double a){a=fmod(a,2*M_PI);return a<0?a+2*M_PI:a;}
static int crst(CR*c,double vx,double vz){double h,n[3];if(bad(gnd(c->x+vx,c->z+vz,&h,n)))return 1;double l=hypot(vx,vz);if(l<1e-9)return 0;double g;if(bad(gnd(c->x+vx/l*90,c->z+vz/l*90,&g,n)))return 1;c->x+=vx;c->z+=vz;c->y=h;return 0;}
static int crtn(CR*c,double t){double y=wp(c->yaw),d=wp(t)-y;if(fabs(d)>.1){double g=fabs(d)<M_PI?(d>0?1:-1):(d>0?-1:1);c->yaw=y+g*.1;return 0;}c->yaw=wp(t);return 1;}
static void crc(CR*c,double*q){q[0]=c->x+2.5*sin(c->yaw);q[2]=c->z+2.5*cos(c->yaw);q[1]=c->y+44+(c->st==2?SC_*EYR[(int)fmod(c->at,176)]:0);}
static double RAD=180;
static int STEP=0;
void crowd1(CR*c,int n){STEP++;
  for(int i=0;i<n;i++){CR*m=c+i;double ax=m->ax,az=m->az,ah=m->ah;int on=m->lf>0;m->lf--;double dx=ax-m->x,dz=az-m->z,l=hypot(dx,dz);
    if(m->st==1){m->at=fmod(m->at+2.083,80);
      if(m->tn){if(crtn(m,m->ty)){m->st=m->tn==1?2:0;m->at=0;m->tn=0;}continue;}
      if(!on){m->st=0;m->at=0;continue;}
      if(crst(m,dx/l*2.64,dz/l*2.64)){m->ty=atan2(dx,dz);m->tn=2;continue;}
      crtn(m,atan2(dx,dz));dx=ax-m->x;dz=az-m->z;if(sqrt(dx*dx+dz*dz+(m->y-ah)*(m->y-ah))<70+2.64){m->ty=atan2(dx,dz);m->tn=1;if(crtn(m,m->ty)){m->st=2;m->at=0;m->tn=0;}}}
    else if(m->st==2){m->at+=1;if(on)crtn(m,atan2(dx,dz));if(m->at>=176){if(on)m->at-=176;else{m->st=0;m->at=0;}}}
    else if(m->st==3){m->at+=.7;if(m->at>=79.5){m->st=0;m->at=0;}}
    else m->at+=1;}
  double q[4][3];for(int i=0;i<n;i++)crc(c+i,q[i]);
  for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){double*A=q[i],*B=q[j];double f=sqrt(pow(A[0]-B[0],2)+pow(A[1]-B[1],2)+pow(A[2]-B[2],2))-RAD;if(f<0){f=-f/2;double dx=A[0]-B[0],dz=A[2]-B[2],l=hypot(dx,dz)+1e-9;double ux=dx/l*f,uz=dz/l*f;crst(c+i,ux,uz);crst(c+j,-ux,-uz);crc(c+i,q[i]);crc(c+j,q[j]);}}}
/* s: n x (x,z,yaw,st,at). steps with apple lasting 'life' */
void crowd(double*s,int n,double ax,double az,int steps,int life){CR c[4];memset(c,0,sizeof c);double nn[3];for(int i=0;i<n;i++){double*p=s+5*i;c[i].x=p[0];c[i].z=p[1];c[i].yaw=p[2];c[i].st=p[3];c[i].at=p[4];gnd(p[0],p[1],&c[i].y,nn);gnd(ax,az,&c[i].ah,nn);c[i].ah+=12;c[i].ax=ax;c[i].az=az;c[i].lf=life;}
  for(int k=0;k<steps;k++)crowd1(c,n);for(int i=0;i<n;i++){double*p=s+5*i;p[0]=c[i].x;p[1]=c[i].z;p[2]=c[i].yaw;p[3]=c[i].st;p[4]=c[i].at;}}
#include "ptab.h"
static double pxt(double at,double rel){int t=((int)(at/4+.5))%44;rel=fmod(rel+4*M_PI,2*M_PI)/(2*M_PI)*16;int k=rel;double f=rel-k;return PTB[t][k&15]*(1-f)+PTB[t][(k+1)&15]*f;}
/* sequence search. st0: 3x(x,z,yaw,st,at) , throws u: k x (wait,x,z) wait = steps from previous landing (first: from state) */
static double prox(const CR*c,double q,double*lt){double x,z;rail(q,*lt,&x,&z);double d[3],a[3];for(int i=0;i<3;i++){d[i]=hypot(c[i].x-x,c[i].z-z);a[i]=atan2(c[i].x-x,c[i].z-z);}
  double s[3];double mx=0;for(int i=0;i<3;i++){if(d[i]<260)return 0;double px=pxt(fmod(c[i].at,176),c[i].yaw-a[i]-M_PI)*pow(455/d[i],2);if(px>768)px=768;double v=1;int t=(int)fmod(c[i].at,176);int ju=t>=96&&t<=110;
    for(int j=0;j<3;j++)if(j!=i&&d[j]<d[i]){double da=remainder(a[i]-a[j],2*M_PI);double w=fabs(sin(da))*d[i]/170;if(ju)w=fmin(1,.55+.55*w);if(!ju){int tj=(int)fmod(c[j].at,176);if(tj>=98&&tj<=107&&w<1)w=fmin(1,.5+.7*w);}if(w<v)v=w;}
    s[i]=v>.05?(200+800*px/768*v)*fmin(1,v+.0):0;}
  double sp=0;for(int i=0;i<3;i++)for(int j=0;j<i;j++){double da=fabs(remainder(a[i]-a[j],2*M_PI));if(da>sp)sp=da;}
  for(int i=0;i<3;i++)if(s[i]>mx)mx=s[i];double r=s[0]+s[1]+s[2]+mx+2400;if(sp>.5)r-=3500*(sp-.5);return r;}
/* --- sequence search with the real rasteriser, centre requirement dropped --- */
static double EY_=100;
static double PIO=.09;void setpio(double x){PIO=x;}
static double qs(const CR*c,double q,double lt){double E[3],D[12],x,z;int st[3],o[15];rail(q,lt,&x,&z);E[0]=x;E[1]=EY_;E[2]=z;double ref=atan2(c[0].x-x,c[0].z-z),lo=1e9,hi=-1e9,pl=1e9,ph=-1e9;
  for(int i=0;i<3;i++){double d=hypot(c[i].x-x,c[i].z-z);if(d<200||d>900)return 0;double a=remainder(atan2(c[i].x-x,c[i].z-z)-ref,2*M_PI);if(a-75/d<lo)lo=a-75/d;if(a+75/d>hi)hi=a+75/d;if(d<pl&&c[i].st==2){pl=d;ph=atan2(c[i].y+45+.1*EYR[(int)fmod(c[i].at,176)]-EY_,d);}int an=c[i].st==2?9:c[i].st==1?4:0,LL=c[i].st==2?176:c[i].st==1?80:120;int t=(int)(fmod(c[i].at,LL)+.5)%LL;st[i]=IDT[an][t];D[4*i]=c[i].x;D[4*i+1]=c[i].y;D[4*i+2]=c[i].z;D[4*i+3]=c[i].yaw;}
  if(hi-lo>1.1)return 0;near_(x,z);eval2(E,ref+(lo+hi)/2,ph+PIO,3,st,D,o,0);double s=0,m=0;for(int i=0;i<3;i++){int*r=o+5*i;double tot=r[1]?(double)r[0]*r[2]/r[1]:r[0]*4.;int cl=r[3];double f=cl>=4?200+800.*((cl>768?768:cl)-4)/764:0,g=tot>0?f*fmin(1,cl/tot):0;s+=g;if(g>m&&c[i].st==2)m=g;}return m>0?s+m+2400:s;}
static int DBG=0;void setdbg(int x){DBG=x;}
double seq2(const double*st0,const double*u,int k,double q0,double qr,double qt,double qw,double*best){
  CR c[3];memset(c,0,sizeof c);double nn[3];for(int i=0;i<3;i++){const double*p=st0+5*i;c[i].x=p[0];c[i].z=p[1];c[i].yaw=p[2];c[i].st=p[3];c[i].at=p[4];gnd(p[0],p[1],&c[i].y,nn);c[i].ax=st0[15];c[i].az=st0[16];c[i].lf=st0[17];gnd(c[i].ax,c[i].az,&c[i].ah,nn);c[i].ah+=12;}
  double bs=0,q=q0;int tot=0;double ax,az;
  for(int m=0;m<=k;m++){int WW=m<k?(int)u[3*m]:345;double bz0=0;
    for(int t=0;t<WW;t++){crowd1(c,3);tot++;q+=qr;
      if(m==k){int e=0,j=0;for(int i=0;i<3;i++){e+=c[i].st==2;int a=(int)c[i].at;if(c[i].st==2&&(a==97||a==99||a==101||a==104||a==107||a==110))j=1;}
        if(t==200&&bs<1000){double D=0;for(int i=0;i<3;i++){double d=hypot(c[i].x-c[1].ax,c[i].z-c[1].az);D+=d<110?0:d;}bs=900-D/3;if(bs<100)bs=100;}if(e>=2&&j){double bw=0,bl=0,b0=0;double mxs=0;for(int i=0;i<3;i++)for(int h=0;h<i;h++){double dd=hypot(c[i].x-c[h].x,c[i].z-c[h].z);if(dd>mxs)mxs=dd;}if(mxs>240)continue;b0=qs(c,q+qw*.5,.15);bw=qw*.5;bl=.15;if(b0>bs-250)for(int a=0;a<4;a++){double w=qw*(a&1),l=.3*(a>>1),s=qs(c,q+w,l);if(s>b0){b0=s;bw=w;bl=l;}}double w2=qw*.5,s=qs(c,q+w2,bl);if(s>b0){b0=s;bw=w2;}s=qs(c,q+bw,.15);if(s>b0){b0=s;bl=.15;}
          if(b0>bs){bs=b0;best[0]=q+bw;best[1]=bl;best[2]=t;best[3]=tot;for(int i=0;i<3;i++){double*p=best+4+5*i;p[0]=c[i].x;p[1]=c[i].z;p[2]=c[i].yaw;p[3]=c[i].st==2?9:c[i].st==1?4:0;p[4]=c[i].st==0?fmod(c[i].at,119):c[i].at;}}}}}
    if(DBG){printf("%d q%.3f ",tot,q);for(int i=0;i<3;i++)printf("%s@%.0f(%.0f,%.0f y%.1f ap %.0f) ",c[i].st==1?"run":c[i].st==2?"EAT":"idle",c[i].at,c[i].x,c[i].z,c[i].yaw,c[i].ax);printf("\n");fflush(stdout);}
    if(m<k){ax=u[3*m+1];az=u[3*m+2];double ah;if(bad(gnd(ax,az,&ah,nn)))return 0;for(int i=0;i<3;i++){double d=sqrt(pow(ax-c[i].x,2)+pow(az-c[i].z,2)+pow(ah+12-c[i].y,2));if(d>594&&d<606)return .1;if(d>600)continue;if(c[i].st!=1)c[i].at=0;c[i].st=1;c[i].tn=0;c[i].ax=ax;c[i].az=az;c[i].ah=ah+12;c[i].lf=338;}q+=qt;double x,z;rail(q,0,&x,&z);if(hypot(x-ax,z-az)>1600)return .3;}}
  return bs;}
double seqopt2(uint64_t seed,double secs,const double*st0,int k,double q0,double qr,double qt,double qw,double wmin,double wmax,double*ub,double*best){
  S=seed*0x9E3779B97F4A7C15ull+88172645463325252ull;for(int i=0;i<9;i++)rnd();double u[12],w[12],b[24],cur=0,bs=0;clock_t t0=clock();int n=0;memset(best,0,160);
  if(ub[0]>0){memcpy(u,ub,sizeof u);cur=seq2(st0,u,k,q0,qr,qt,qw,best);}
  else while(n<25&&(clock()-t0)<secs*.4*CLOCKS_PER_SEC){for(int m=0;m<k;m++){double bx=m?w[3*m-2]:st0[15],bz=m?w[3*m-1]:st0[16];w[3*m]=(int)(wmin+(wmax-wmin)*rnd());double a=rnd()*2*M_PI,r=30+520*rnd();w[3*m+1]=bx+r*sin(a);w[3*m+2]=bz+r*cos(a);}double s=seq2(st0,w,k,q0,qr,qt,qw,b);if(s>1000)n++;if(s>cur){cur=s;memcpy(u,w,sizeof u);memcpy(best,b,sizeof b);memcpy(ub,u,sizeof u);}}
  bs=cur;double t,tt0=(double)(clock()-t0)/CLOCKS_PER_SEC;
  while((t=((double)(clock()-t0)/CLOCKS_PER_SEC-tt0)/(secs-tt0))<1){double T=70*pow(.04,t);memcpy(w,u,sizeof u);int m=(int)(k*rnd());double sc=pow(10,-2*rnd());if(rnd()<.4){w[3*m]=floor(w[3*m]+120*sc*gau()+.5);if(w[3*m]<wmin)w[3*m]=wmin;if(w[3*m]>wmax)w[3*m]=wmax;}if(rnd()<.8){w[3*m+1]+=150*sc*gau();w[3*m+2]+=150*sc*gau();}
    n++;double s=seq2(st0,w,k,q0,qr,qt,qw,b);if(s>=cur||rnd()<exp((s-cur)/T)){cur=s;memcpy(u,w,sizeof u);if(s>bs){bs=s;memcpy(ub,u,sizeof u);memcpy(best,b,sizeof b);}}}
  best[19]=n;return bs;}
double qstest(const double*b,double q,double lt){CR c[3];memset(c,0,sizeof c);double nn[3];for(int i=0;i<3;i++){const double*p=b+4+5*i;c[i].x=p[0];c[i].z=p[1];c[i].yaw=p[2];c[i].st=p[3]==9?2:p[3]==4?1:0;c[i].at=p[4];gnd(p[0],p[1],&c[i].y,nn);}return qs(c,q,lt);}
/* fast sprite scorer */
static unsigned char (*SPR)[64][48]; static int SO[10],SN[10]={60,0,0,0,40,0,0,0,0,88}; static float (*SCN);
#define NYW 48
void mkspr(void){int tot=0;for(int a=0;a<10;a++){SO[a]=tot;tot+=SN[a]*NYW;}SPR=calloc(tot,64*48);SCN=calloc(tot,4);double t15=tan(M_PI/12);double E[3]={0,50,0};float z[W*H];double eps=EP;EP=0;
  for(int a=0;a<10;a++)for(int t=0;t<SN[a];t++)for(int k=0;k<NYW;k++){double yaw=M_PI+k*2*M_PI/NYW;E[1]=50+(a==9?.1*EYR[2*t]:0);double D[4]={0,0,455,yaw},R_[2]={cos(yaw),sin(yaw)},F[11]={-1,0,0,0,1,0,0,0,1,24/t15,24/t15};for(int i=0;i<W*H;i++)z[i]=9;int st=IDT[a][2*t];draw(MT[st],MS[st],MC[st],R_,D,E,F,z);int id=SO[a]+t*NYW+k;for(int i=0;i<W*H;i++)if(z[i]<8){SPR[id][i%W][i/W]=1;SCN[id]++;}}EP=eps;}
int sprget(int a,int t,int k,unsigned char*o){memcpy(o,SPR[SO[a]+t*NYW+k],64*48);return SCN[SO[a]+t*NYW+k];}
static double fs(const CR*c,double q,double lt,double ey,double pio,double yo){double x,z,d[3],a[3],e[3];rail(q,lt,&x,&z);int o[3]={0,1,2};double ref=atan2(c[0].x-x,c[0].z-z),lo=1e9,hi=-1e9;
  for(int i=0;i<3;i++){d[i]=hypot(c[i].x-x,c[i].z-z);if(d[i]<250||d[i]>800)return 0;a[i]=remainder(atan2(c[i].x-x,c[i].z-z)-ref,2*M_PI);if(a[i]-75/d[i]<lo)lo=a[i]-75/d[i];if(a[i]+75/d[i]>hi)hi=a[i]+75/d[i];e[i]=(c[i].y+50-ey)/d[i];}
  if(hi-lo>.85)return 0;for(int i=0;i<2;i++)for(int j=0;j<2-i;j++)if(d[o[j]]>d[o[j+1]]){int t=o[j];o[j]=o[j+1];o[j+1]=t;}
  double mid=(lo+hi)/2+yo;int fr=c[o[0]].st==2?o[0]:c[o[1]].st==2?o[1]:o[2];double pit=e[fr]+.1*EYR[(int)fmod(c[fr].at,176)]*(c[fr].st==2)/d[fr]+pio;
  unsigned char can[64*48];memset(can,0,sizeof can);double s=0,m=0;const double FF=89.57;
  for(int n=0;n<3;n++){int i=o[n];int an=c[i].st==2?9:c[i].st==1?4:0;double LL=an==9?176:an==4?80:120;int t=(int)(fmod(c[i].at,LL)/2);double rel=(c[i].yaw-(a[i]+ref)-M_PI)/(2*M_PI)*NYW;int k=(int)floor(rel+.5);k=((k%NYW)+NYW)%NYW;int id=SO[an]+t*NYW+k;const unsigned char(*S_)[48]=(const void*)SPR[id];
    double cx=31.5-FF*tan(a[i]-mid),cy=23.5-FF*tan(e[i]+(an==9?.1*EYR[2*t]/d[i]:0)-pit),r=d[i]/455;int x0=(int)floor(cx-32/r),x1=(int)ceil(cx+32/r),y0=(int)floor(cy-24/r),y1=(int)ceil(cy+24/r);if(x0<0)x0=0;if(y0<0)y0=0;if(x1>63)x1=63;if(y1>47)y1=47;int cl=0,ce=0;
    for(int X=x0;X<=x1;X++){int sx=(int)(31.5+(X-cx)*r+.5);if(sx<0||sx>63)continue;const unsigned char*col=S_[sx];double sy=23.5+(y0-cy)*r+.5;for(int Y=y0;Y<=y1;Y++,sy+=r){if(sy<0||sy>=48)continue;if(col[(int)sy]&&!can[X*48+Y]){can[X*48+Y]=1;cl++;if(X>=30&&X<=33&&Y>=22&&Y<=25)ce++;}}}
    double tot=SCN[id]/(r*r);double f=cl>=4?200+800.*((cl>768?768:cl)-4)/764:0,g=tot>0?f*fmin(1,cl/tot):0;s+=g;if(ce>1&&c[i].st==2)m=g;if(DBG)printf("  mon%d d%.0f clr%d tot%.0f ce%d cx%.0f cy%.0f\n",i,d[i],cl,tot,ce,cx,cy);}
  return m>0?s+m+2400:s;}
double fstest(const double*b,double q,double lt,double ey,double pio,double yo){CR c[3];memset(c,0,sizeof c);double nn[3];for(int i=0;i<3;i++){const double*p=b+4+5*i;c[i].x=p[0];c[i].z=p[1];c[i].yaw=p[2];c[i].st=p[3]==9?2:p[3]==4?1:0;c[i].at=p[4];gnd(p[0],p[1],&c[i].y,nn);}return fs(c,q,lt,ey,pio,yo);}
static double BR=104;void setbr(double x){BR=x;}
static int blocked(CR*c,double ax,double az,double ah,double cx,double cz){double l=hypot(cx-ax,cz-az),ux=(cx-ax)/l,uz=(cz-az)/l;for(int i=0;i<3;i++){double p[3];crc(c+i,p);for(double s=0;s<l-60;s+=25){double x=ax+ux*s,z=az+uz*s,y=ah+12+s*.27-s*s*.0001;if(pow(x-p[0],2)+pow(y-p[1],2)+pow(z-p[2],2)<BR*BR)return 1;}}return 0;}
double seq3(const double*st0,const double*u,int k,double q0,double qr,double qt,double qw,double*best){
  CR c[3];memset(c,0,sizeof c);double nn[3];for(int i=0;i<3;i++){const double*p=st0+5*i;c[i].x=p[0];c[i].z=p[1];c[i].yaw=p[2];c[i].st=p[3];c[i].at=p[4];gnd(p[0],p[1],&c[i].y,nn);c[i].ax=st0[15+3*i];c[i].az=st0[16+3*i];c[i].lf=st0[17+3*i];gnd(c[i].ax,c[i].az,&c[i].ah,nn);c[i].ah+=12;}
  double bs=0,q=q0;int tot=0;double ax,az;
  for(int m=0;m<=k;m++){int WW=m<k?(int)u[3*m]:345;double bz0=0;
    for(int t=0;t<WW;t++){crowd1(c,3);tot++;q+=qr;
      if(m==k&&t%3==0){int e=0;for(int i=0;i<3;i++)e+=c[i].st==2;if(t==201&&bs<1000){double D=0;for(int i=0;i<3;i++){double d=hypot(c[i].x-c[1].ax,c[i].z-c[1].az);D+=d<110?0:d;}bs=900-D/3;if(bs<100)bs=100;}
        if(e<1)continue;double mxs=0;for(int i=0;i<3;i++)for(int h=0;h<i;h++){double dd=hypot(c[i].x-c[h].x,c[i].z-c[h].z);if(dd>mxs)mxs=dd;}if(mxs>290)continue;
        double b0=0,bw=qw*.5,bl=.15,by=-.04;for(int a=0;a<2;a++){double s=fs(c,q+bw,bl,100,.07,a?.03:-.04);if(s>b0){b0=s;by=a?.03:-.04;}}
        if(b0>bs-350&&b0>1000){static const double PQ[3]={0,.5,1};for(int a=0;a<3;a++)for(int h=0;h<2;h++){double s=fs(c,q+qw*PQ[a],.3*h,100,.07,by);if(s>b0){b0=s;bw=qw*PQ[a];bl=.3*h;}}double s=fs(c,q+bw,bl,100,.04,by);if(s>b0)b0=s;s=fs(c,q+bw,bl,100,.1,by);if(s>b0)b0=s;}
        if(b0>bs){bs=b0;best[0]=q+bw;best[1]=bl;best[2]=t;best[3]=tot;for(int i=0;i<3;i++){double*p=best+4+5*i;p[0]=c[i].x;p[1]=c[i].z;p[2]=c[i].yaw;p[3]=c[i].st==2?9:c[i].st==1?4:0;p[4]=c[i].st==0?fmod(c[i].at,119):c[i].at;}}}}
    if(DBG){printf("%d q%.3f ",tot,q);for(int i=0;i<3;i++)printf("%s@%.0f(%.0f,%.0f y%.1f ap %.0f) ",c[i].st==1?"run":c[i].st==2?"EAT":"idle",c[i].at,c[i].x,c[i].z,c[i].yaw,c[i].ax);printf("\n");fflush(stdout);}
    if(m<k){ax=u[3*m+1];az=u[3*m+2];double ah;if(bad(gnd(ax,az,&ah,nn)))return 0;{double cx,cz;rail(q+qt,0,&cx,&cz);if(blocked(c,ax,az,ah,cx,cz))return .2;}for(int i=0;i<3;i++){double d=sqrt(pow(ax-c[i].x,2)+pow(az-c[i].z,2)+pow(ah+12-c[i].y,2));if(d>594&&d<606)return .1;if(d>600||c[i].st==3)continue;if(c[i].st!=1)c[i].at=0;c[i].st=1;c[i].tn=0;c[i].ax=ax;c[i].az=az;c[i].ah=ah+12;c[i].lf=338;}q+=qt;double x,z;rail(q,0,&x,&z);if(hypot(x-ax,z-az)>1600)return .3;}}
  if(bs>5550){for(int i=0;i<3;i++){const double*p=best+4+5*i;c[i].x=p[0];c[i].z=p[1];c[i].yaw=p[2];c[i].st=p[3]==9?2:p[3]==4?1:0;c[i].at=p[4];gnd(p[0],p[1],&c[i].y,nn);}double r=0,sv=PIO;PIO=.06;r=qs(c,best[0],best[1]);PIO=.1;double s=qs(c,best[0],best[1]);if(s>r)r=s;PIO=sv;if(r>5700){PIO=.08;s=qs(c,best[0]+.015,best[1]);if(s>r)r=s;s=qs(c,best[0]-.015,best[1]);if(s>r)r=s;PIO=sv;}bs=r<5000?5000:r;}
  return bs;}
double seqopt3(uint64_t seed,double secs,const double*st0,int k,double q0,double qr,double qt,double qw,double wmin,double wmax,double*ub,double*best){
  S=seed*0x9E3779B97F4A7C15ull+88172645463325252ull;for(int i=0;i<9;i++)rnd();double u[12],w[12],b[24],cur=0,bs=0;clock_t t0=clock();int n=0;memset(best,0,160);
  if(ub[0]>0){memcpy(u,ub,sizeof u);cur=seq3(st0,u,k,q0,qr,qt,qw,best);}
  else while(n<25&&(clock()-t0)<secs*.4*CLOCKS_PER_SEC){for(int m=0;m<k;m++){double bx=m?w[3*m-2]:st0[15],bz=m?w[3*m-1]:st0[16];w[3*m]=(int)(wmin+(wmax-wmin)*rnd());double a=rnd()*2*M_PI,r=30+520*rnd();w[3*m+1]=bx+r*sin(a);w[3*m+2]=bz+r*cos(a);}double s=seq3(st0,w,k,q0,qr,qt,qw,b);if(s>1000)n++;if(s>cur){cur=s;memcpy(u,w,sizeof u);memcpy(best,b,sizeof b);memcpy(ub,u,sizeof u);}}
  bs=cur;double t,tt0=(double)(clock()-t0)/CLOCKS_PER_SEC;
  while((t=((double)(clock()-t0)/CLOCKS_PER_SEC-tt0)/(secs-tt0))<1){double T=70*pow(.04,t);memcpy(w,u,sizeof u);int m=(int)(k*rnd());double sc=pow(10,-2*rnd());if(rnd()<.4){w[3*m]=floor(w[3*m]+120*sc*gau()+.5);if(w[3*m]<wmin)w[3*m]=wmin;if(w[3*m]>wmax)w[3*m]=wmax;}if(rnd()<.8){w[3*m+1]+=150*sc*gau();w[3*m+2]+=150*sc*gau();}
    n++;double s=seq3(st0,w,k,q0,qr,qt,qw,b);if(s>=cur||rnd()<exp((s-cur)/T)){cur=s;memcpy(u,w,sizeof u);if(s>bs){bs=s;memcpy(ub,u,sizeof u);memcpy(best,b,sizeof b);}}}
  best[19]=n;return bs;}
