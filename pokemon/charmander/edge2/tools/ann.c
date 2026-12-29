#include "simg2.c"
typedef struct{double x,y,z,yaw;int st;int tn;double at;int tgt,app;int hit;int tm;} CH; // st:0 idle 1 run 2 jump 3 shake 4 wander/other(frozen) 5 roar(summon)
static long IDL;static double IDP=1.;void setidp(double x){IDP=x;}
typedef struct{int on,fly,bn;double p[3],v[3],pr[3];double rest;int hitany;} AP;
#define NA 40
typedef struct{CH c[6];int n;int idl;AP a[NA];int na;int T;double p,yw,ty,vr;int cf,dl,k,k_;} SM;
#define EP0 4.41
static double EYP[1100][3];static double YN[6],RT[6][26];void setcart(const double*e,const double*yn,const double*rt){memcpy(EYP,e,24*1040);memcpy(YN,yn,48);memcpy(RT,rt,6*26*8);}
#define PARK 4.405
static double EGE[3]={-6448.71,227.56,1227.66};void setegg(const double*e){memcpy(EGE,e,24);}static __thread int EH;
static void eyep(double p,double*E){if(p<PARK){memcpy(E,EGE,24);return;}double u=(p-EP0)/.0005;int i=u;if(i<0)i=0;if(i>1038)i=1038;u-=i;for(int j=0;j<3;j++)E[j]=EYP[i][j]+u*(EYP[i+1][j]-EYP[i][j]);}
static double RHO[1100],SCL[1100];void setcart2(const double*r,const double*s){memcpy(RHO,r,8*1040);memcpy(SCL,s,8*1040);}
static double tb(const double*A,double p){double u=(p-EP0)/.0005;if(u<0)u=0;int i=u;if(i>1038)i=1038;u-=i;return A[i]+u*(A[i+1]-A[i]);}
static double rate(const SM*s){return .0005*(1+.25*cos(s->vr))*tb(SCL,s->p);}
#define TR .019
#define DZ .21
#define HP 1.5707963
static double lands(const SM*s,double d){int k=s->k+(d>0?1:-1);return tb(RHO,s->p)+k*HP;}
static void docturn(SM*s,double d){s->k+=d>0?1:-1;s->vr=s->k*HP;s->yw=tb(RHO,s->p)+s->vr;s->cf=18;}
static void aimto(SM*s,double y){s->ty=y;s->dl=5;double d=y-s->yw;if(fabs(d)>.6&&fabs(y-lands(s,d))<fabs(d)-.35)docturn(s,d);}
static void cart1(SM*s){if(s->cf>0){s->cf--;return;}if(s->dl>0)s->dl--;else{double d=s->ty-s->yw;if(d>TR)d=TR;if(d<-TR)d=-TR;s->yw+=d;}double w=tb(RHO,s->p)+s->vr,o=s->yw-w;if(o>DZ)s->vr+=o-DZ;else if(o<-DZ)s->vr+=o+DZ;double v=s->vr-s->k*HP;if(v>.3*M_PI)s->k++;else if(v<-.3*M_PI)s->k--;if(s->p>=PARK)s->p+=rate(s);}
int smsize(){return sizeof(SM);}
static int typ(double x,double z){int t;ground(x,z,0,&t);return t&0xffffff;}
static inline int forb(double x,double z){return pl_[leafat(x,z)].fb;}
static int stepw(CH*c,double vx,double vz){if(forb(c->x+vx,c->z+vz))return 1;double l=sqrt(vx*vx+vz*vz);if(l<1e-9)return 0;if(forb(c->x+vx/l*54,c->z+vz/l*54))return 1;c->x+=vx;c->z+=vz;c->y=ground(c->x,c->z,0,0);return 0;}
static double wrp(double a){while(a<0)a+=2*M_PI;while(a>=2*M_PI)a-=2*M_PI;return a;}
static void turn(CH*c,double t,double s){double y=wrp(c->yaw),d=wrp(t)-y;if(fabs(d)>s){double g=fabs(d)<M_PI?(d>0?1:-1):(d>0?-1:1);c->yaw=y+g*s;}else c->yaw=wrp(t);}
static const float JY[101]={56.0,56.0,55.9,55.8,55.7,55.6,55.4,55.2,55.0,54.8,54.5,54.3,54.1,53.8,53.6,53.4,53.2,53.0,52.9,52.8,52.7,52.6,52.5,52.5,52.4,52.4,52.4,52.4,52.4,52.4,52.4,52.5,52.5,52.5,52.6,52.6,52.6,52.6,52.6,52.7,52.7,52.9,52.4,51.4,50.1,48.6,47.0,45.6,44.5,43.9,43.9,45.4,48.8,53.9,60.3,67.7,75.8,84.3,92.9,101.2,108.7,115.2,120.6,125.1,128.7,131.4,133.5,134.9,135.6,135.8,135.4,133.9,131.6,128.3,124.2,119.3,113.5,107.0,99.7,91.7,82.9,74.5,67.3,61.2,56.2,52.3,49.3,47.3,46.0,45.6,45.9,46.9,48.4,50.5,53.0,56.0,56.0,56.0,56.0,56.0,56.0},JZ[101]={-7.5,-7.4,-7.2,-6.9,-6.4,-5.8,-5.2,-4.5,-3.7,-2.9,-2.1,-1.3,-0.5,0.3,1.1,1.8,2.4,2.9,3.4,3.7,3.9,4.0,4.1,4.2,4.3,4.4,4.5,4.6,4.6,4.7,4.8,4.8,4.9,4.9,5.0,5.0,5.1,5.1,5.1,5.1,5.1,5.1,5.1,5.1,5.1,5.0,5.0,5.0,4.9,4.9,4.8,4.7,4.4,4.0,3.4,2.8,2.2,1.4,0.6,-0.2,-1.1,-2.0,-2.8,-3.6,-4.4,-5.1,-5.8,-6.4,-6.8,-7.2,-7.4,-7.5,-7.5,-7.5,-7.5,-7.5,-7.5,-7.5,-7.5,-7.5,-7.5,-7.5,-7.5,-7.5,-7.5,-6.8,-5.2,-3.3,-1.7,-1.0,-1.5,-2.7,-4.3,-5.8,-7.0,-7.5,-7.5,-7.5,-7.5,-7.5,-7.5};
static void coll(CH*c,double*q){double y=56,z=-7.5;if(c->st==2){int t=(int)(c->at+.5);if(t>100)t=100;y=JY[t];z=JZ[t];}q[0]=c->x+z*sin(c->yaw);q[1]=c->y+y;q[2]=c->z+z*cos(c->yaw);}
static int turnd(CH*c,double t,double s){double y=wrp(c->yaw),d=wrp(t)-y;turn(c,t,s);return fabs(d)<=s;}
static void notify(SM*s,int a){AP*p=&s->a[a];for(int i=0;i<s->n;i++){CH*c=&s->c[i];if(c->st==3||c->st==5||c->st==6)continue;double d=sqrt(pow(c->x-p->p[0],2)+pow(c->y-p->p[1],2)+pow(c->z-p->p[2],2));if(d<600){c->app=a;c->tgt=a;if(c->st!=1)c->at=0;else c->at+=1;c->st=1;c->tn=0;c->tm=0;c->hit=0;}}}
static __thread int EVN,EV_[64];
static void apstep(SM*s,int k){AP*a=&s->a[k];double*p=a->p,*v=a->v;int ty;double N[3],h=ground(p[0],p[2],N,&ty);ty&=0xffffff;double d=p[1]-h;
 if(d<=.375){if(d<-.375){double A_[3],b[3];memcpy(A_,a->pr,24);memcpy(b,p,24);memcpy(a->pr,p,24);int i=16;while(i--){for(int q=0;q<3;q++)p[q]=(A_[q]+b[q])*.5;h=ground(p[0],p[2],N,&ty);if(fabs(p[1]-h)<=.375){p[1]=h;break;}if(p[1]<h)memcpy(b,p,24);else memcpy(A_,p,24);}if(i<0)p[1]=h;ty&=0xffffff;}else memcpy(a->pr,p,24);
  double sp=sqrt(v[0]*v[0]+v[1]*v[1]+v[2]*v[2]),u[3]={v[0]/sp,v[1]/sp,v[2]/sp};double m=mu(ty);p[1]=h+12;if(m==0){a->fly=2;a->rest=0;EV_[EVN++]=k;a->bn++;return;}sp*=m;if(sp<13&&N[1]<.866)sp=13;
  if(sp<13){a->fly=0;a->rest=0;}else{double q=2*(u[0]*N[0]+u[1]*N[1]+u[2]*N[2]);for(int j=0;j<3;j++){v[j]=(u[j]-q*N[j])*sp;p[j]+=v[j]*.5;}}
  EV_[EVN++]=k;a->bn++;return;}
 memcpy(a->pr,p,24);double vl=sqrt(v[0]*v[0]+v[1]*v[1]+v[2]*v[2]),sp=vl*.5,bf=sp;int bi=-1;double bc[3];
 for(int i=0;i<s->n;i++){double q[3],e[3],D=0,f=0;coll(&s->c[i],q);for(int j=0;j<3;j++){e[j]=q[j]-p[j];D+=e[j]*e[j];f+=e[j]*v[j]/vl;}if(f>0){double w=54.*54-D+f*f;if(w<0)continue;double g=f-sqrt(w);if(g<bf){bf=g;bi=i;memcpy(bc,q,24);}}}
 if(bi>=0){double q[3],nn[3],l=0,u[3]={v[0]/vl,v[1]/vl,v[2]/vl};for(int j=0;j<3;j++){q[j]=p[j]+bf*u[j];nn[j]=q[j]-bc[j];l+=nn[j]*nn[j];}l=sqrt(l);double dt=0;for(int j=0;j<3;j++){nn[j]/=l;dt+=u[j]*nn[j];}double w[3];l=0;for(int j=0;j<3;j++){w[j]=(u[j]-2*dt*nn[j])*sp*.5-(j==1?.6:0);l+=w[j]*w[j];}if(sqrt(l)<10)for(int j=0;j<3;j++)w[j]=nn[j]*10;for(int j=0;j<3;j++){v[j]=w[j];p[j]=q[j]+w[j]*.5;}
  CH*c=&s->c[bi];a->hitany++;EV_[EVN++]=-1-bi;return;}
 if(s->p<PARK){double e[3]={-6525-p[0],298-p[1],1184-p[2]},D=0,f=0;for(int j=0;j<3;j++){D+=e[j]*e[j];f+=e[j]*v[j]/vl;}double w=102.*102-D+f*f;if(f>0&&w>0&&f-sqrt(w)<sp)EH=1;}
 v[1]-=.6;for(int j=0;j<3;j++)p[j]+=v[j]*.5;if(p[1]<-900)a->on=0;}
static void p2(AP*a){a->p[1]-=2;a->rest+=1;if(a->rest>57)a->on=0;}
int add(SM*s,const double*p,const double*v){for(int k=0;k<NA;k++)if(!s->a[k].on){int used=0;for(int i=0;i<s->n;i++)if(s->c[i].app==k||s->c[i].tgt==k)used=1;if(used)continue;AP*a=&s->a[k];memset(a,0,sizeof*a);a->on=a->fly=1;memcpy(a->p,p,24);memcpy(a->v,v,24);memcpy(a->pr,p,24);if(k>=s->na)s->na=k+1;return k;}return -1;}
static void search(SM*s,CH*c){double bd=600;int b=-1;double cd=1e9;for(int k=0;k<s->na;k++)if(s->a[k].on){double*p=s->a[k].p,d=sqrt(pow(c->x-p[0],2)+pow(c->y-p[1],2)+pow(c->z-p[2],2));if(d<cd){cd=d;b=k;}}if(b>=0&&cd<bd&&s->a[b].fly!=1&&b!=c->app){c->app=b;c->tgt=b;c->st=1;c->tn=0;c->at=0;}}
void run(SM*s,int n){while(n-->0){s->T++;cart1(s);
EVN=0;
 for(int k=0;k<s->na;k++){AP*a=&s->a[k];if(!a->on)continue;if(a->fly==1)apstep(s,k);else if(a->fly==2){p2(a);}else{a->rest+=.5;if(a->rest>170)a->on=0;}}
 double PE_[3];eyep(s->p,PE_);for(int i=0;i<s->n;i++){CH*c=&s->c[i];AP*a=c->tgt>=0?&s->a[c->tgt]:0;c->tm++;
  if(c->st==0||c->st==4||c->st==7){double dx=PE_[0]-c->x,dy=PE_[1]-c->y,dz=PE_[2]-c->z;if(dx*dx+dy*dy+dz*dz<333.3*333.3){c->st=8;c->at=0;c->tn=0;c->tgt=-1;c->hit=0;}}
  if(c->st==8){c->at+=.5;if(!c->tn)c->tn=(int)(wrp(atan2(PE_[0]-c->x,PE_[2]-c->z))*1e6)+1;if(turnd(c,(c->tn-1)*1e-6,.1))c->tn=0;if(c->at>=55){c->st=0;c->at=0;c->tn=0;}search(s,c);continue;}
  if(c->st==7){c->at+=1;if(c->tm>30){c->st=0;c->at=0;continue;}if(c->at>=32)c->at-=32;search(s,c);if(c->st==7&&stepw(c,2.64*sin(c->yaw),2.64*cos(c->yaw))){c->st=0;c->at=0;}continue;}if(c->st==4){stepw(c,.66*sin(c->yaw),.66*cos(c->yaw));}if(c->st==0&&c->at>=59.5&&c->hit<9999){c->hit=9999;s->idl+=40;}if((c->st==0||c->st==4)&&c->hit==9999)s->idl++;if(c->st==0||c->st==4){c->at+=c->st==0?.5:0;if(c->st==0&&c->at>=60)c->at-=60;search(s,c);continue;}
  if(c->st==1){
   #define FIN(r_) {c->tn=0;c->st=(r_)?2:0;c->at=0;}
   if(c->tn){c->at+=1;if(c->at>=32)c->at-=32;int re=c->tn>0;if(turnd(c,(abs(c->tn)-1)*1e-6,.1))FIN(re);continue;}
   if(!a||!a->on){c->st=0;c->at=0;continue;}c->at+=1;if(c->at>=32)c->at-=32;double dx=a->p[0]-c->x,dz=a->p[2]-c->z,l=sqrt(dx*dx+dz*dz),hs=80*.033;if(stepw(c,dx/l*hs,dz/l*hs)){double h=wrp(atan2(dx,dz));if(turnd(c,h,.1))FIN(0)else c->tn=-(int)(h*1e6)-1;continue;}turn(c,atan2(dx,dz),.1);double d=sqrt(pow(c->x-a->p[0],2)+pow(c->y-a->p[1],2)+pow(c->z-a->p[2],2));if(d<40+hs){double h=wrp(atan2(a->p[0]-c->x,a->p[2]-c->z));if(turnd(c,h,.1))FIN(1)else c->tn=(int)(h*1e6)+1;}continue;}
  if(c->st==2){c->at+=1;if(a&&a->on){if(!c->tn)c->tn=(int)(wrp(atan2(a->p[0]-c->x,a->p[2]-c->z))*1e6)+1;if(turnd(c,(c->tn-1)*1e-6,.1))c->tn=0;}if(c->at>=100){c->tn=0;if(a&&a->on)c->at-=100;else{c->st=0;c->at=0;}}continue;}
  if(c->st==3){c->at+=.5;if(c->at>=30){c->st=0;c->at=0;search(s,c);}continue;}
  if(c->st==5){c->at+=.5;continue;}}
for(int e_=0;e_<EVN;e_++){if(EV_[e_]>=0)notify(s,EV_[e_]);else{CH*c=&s->c[-1-EV_[e_]];if(c->st!=3){c->st=3;c->tn=0;c->at=0;c->app=-1;}}}
 double q[6][3];for(int i=0;i<s->n;i++)coll(&s->c[i],q[i]);
 for(int i=0;i<s->n;i++)for(int j=i+1;j<s->n;j++){double*A_=q[i],*B=q[j];double f=sqrt(pow(A_[0]-B[0],2)+pow(A_[1]-B[1],2)+pow(A_[2]-B[2],2))-108;if(f<0){f=-f/2;double dx=A_[0]-B[0],dz=A_[2]-B[2],l=sqrt(dx*dx+dz*dz)+1e-9;double ux=dx/l*f,uz=dz/l*f;stepw(&s->c[i],ux,uz);coll(&s->c[i],q[i]);dx=q[j][0]-q[i][0]*0-A_[0]*1;dx=B[0]-A_[0];dz=B[2]-A_[2];l=sqrt(dx*dx+dz*dz)+1e-9;stepw(&s->c[j],dx/l*f,dz/l*f);coll(&s->c[j],q[j]);}}
}}

static void vdir(const double*E,double yaw,double pit,const double*cv,double*v){double d[3]={1870*cos(pit)*sin(yaw),1870*sin(pit)+100,1870*cos(pit)*cos(yaw)},n=sqrt(d[0]*d[0]+d[1]*d[1]+d[2]*d[2]);for(int j=0;j<3;j++)v[j]=50*d[j]/n+cv[j];}
#include <math.h>
#include <string.h>
#include <stdlib.h>
#define PW 112
#define PH 72
#define FO 44.78345
typedef float V3[3];
static const V3*MT[1024];static int MS[1024];static const V3*TT;static int TN;static const unsigned char*TC;
void setm(int s,const float*p,int n){MT[s]=(const V3*)p;MS[s]=n;}
void sett(const float*p,int n,const unsigned char*c){TT=(const V3*)p;TN=n;TC=c;}
static __thread float Z0[PH][PW],ZM[PH][PW];static __thread signed char ID[PH][PW];static __thread int IC[6][PH+1][PW+1],IU[6][PH+1][PW+1];static __thread unsigned char MK[PH][PW];
static void tri(const double s[3][3],float(*zb)[PW]){double ar=(s[1][0]-s[0][0])*(s[2][1]-s[0][1])-(s[2][0]-s[0][0])*(s[1][1]-s[0][1]);if(ar==0)return;
 double ymin=fmin(s[0][1],fmin(s[1][1],s[2][1])),ymax=fmax(s[0][1],fmax(s[1][1],s[2][1])),xmin=fmin(s[0][0],fmin(s[1][0],s[2][0])),xmax=fmax(s[0][0],fmax(s[1][0],s[2][0]));if(ymax<=0||ymin>=PH||xmax<=0||xmin>=PW)return;
 double zx=((s[1][2]-s[0][2])*(s[2][1]-s[0][1])-(s[2][2]-s[0][2])*(s[1][1]-s[0][1]))/ar,zy=((s[2][2]-s[0][2])*(s[1][0]-s[0][0])-(s[1][2]-s[0][2])*(s[2][0]-s[0][0]))/ar;
 int r0=ceil(fmax(0,ymin)),r1=(int)ceil(fmin(PH,ymax))-1;double e[3][3];for(int i=0;i<3;i++){int j=(i+1)%3;e[i][0]=s[j][1]-s[i][1];}
 for(int r=r0;r<=r1;r++){double y=r,a=1e9,b=-1e9;for(int i=0;i<3;i++){int j=(i+1)%3;double y0=s[i][1],y1=s[j][1];if(y0==y1)continue;if((y>=y0&&y<y1)||(y>=y1&&y<y0)){double x=s[i][0]+(s[j][0]-s[i][0])*(y-y0)/(y1-y0);if(x<a)a=x;if(x>b)b=x;}}
  if(b<a)continue;int P=ceil(a-.12),Q=(int)floor(b+.12);if(P<0)P=0;if(Q>PW-1)Q=PW-1;double z=s[0][2]+zx*(P-s[0][0])+zy*(r-s[0][1]);float*q=zb[r];for(int x=P;x<=Q;x++,z+=zx)if(z<q[x])q[x]=z;}}
typedef struct{int nv;float(*v)[3];int*ix;}IM;static IM im[1025];
static void mkim(IM*q,const float*p,int n){q->v=malloc(n*36);q->ix=malloc(n*12);q->nv=0;for(int i=0;i<3*n;i++){int k;for(k=q->nv-1;k>=0;k--)if(q->v[k][0]==p[3*i]&&q->v[k][1]==p[3*i+1]&&q->v[k][2]==p[3*i+2])break;if(k<0){k=q->nv++;memcpy(q->v[k],p+3*i,12);}q->ix[i]=k;}}
static void drawm(const IM*q,int n,const unsigned char*c,const double*R,const double*T,const double*E,const double*F,float(*zb)[PW]){static __thread float vv[8192][3],sv[8192][3];float G[12];{double r0=R?R[0]:1,r1=R?R[1]:0,tx=(T?T[0]:0)-E[0],ty=(T?T[1]:0)-E[1],tz=(T?T[2]:0)-E[2];for(int j=0;j<3;j++){double a=F[3*j],b=F[3*j+1],d=F[3*j+2];G[4*j]=a*r0-d*r1;G[4*j+1]=b;G[4*j+2]=a*r1+d*r0;G[4*j+3]=a*tx+b*ty+d*tz;}}
 int m0=q->nv;for(int i=0;i<m0;i++){float x=q->v[i][0],y=q->v[i][1],z=q->v[i][2];float a=G[0]*x+G[1]*y+G[2]*z+G[3],b=G[4]*x+G[5]*y+G[6]*z+G[7],d=G[8]*x+G[9]*y+G[10]*z+G[11];vv[i][0]=a;vv[i][1]=b;vv[i][2]=d;float w=1/d;sv[i][0]=PW/2+(float)FO*a*w;sv[i][1]=PH/2-(float)FO*b*w;sv[i][2]=.1f-w;}
 for(int i=0;i<n;i++){const int*ix=q->ix+3*i;int in=(vv[ix[0]][2]>10)+(vv[ix[1]][2]>10)+(vv[ix[2]][2]>10);if(!in)continue;double s[4][3];int m=0;
  if(in==3){m=3;const float*a=sv[ix[0]],*b=sv[ix[1]],*d=sv[ix[2]];if((a[0]<0&&b[0]<0&&d[0]<0)||(a[1]<0&&b[1]<0&&d[1]<0)||(a[0]>PW&&b[0]>PW&&d[0]>PW)||(a[1]>PH&&b[1]>PH&&d[1]>PH))continue;if(!c||(c[i]&1)){if((b[0]-a[0])*(d[1]-a[1])-(d[0]-a[0])*(b[1]-a[1])>=0)continue;}for(int j=0;j<3;j++){s[0][j]=a[j];s[1][j]=b[j];s[2][j]=d[j];}tri((const double(*)[3])s,zb);continue;}
  double pl[4][3];for(int k=0;k<3;k++){int j=(k+1)%3;float*A_=vv[ix[k]],*B_=vv[ix[j]];if(A_[2]>10){for(int z=0;z<3;z++)pl[m][z]=A_[z];m++;}if((A_[2]>10)!=(B_[2]>10)){double f=(10-A_[2])/(B_[2]-A_[2]);for(int z=0;z<3;z++)pl[m][z]=A_[z]+f*(B_[z]-A_[z]);pl[m][2]=10.0001;m++;}}
  for(int k=0;k<m;k++){double d=pl[k][2];s[k][0]=PW/2+FO*pl[k][0]/d;s[k][1]=PH/2-FO*pl[k][1]/d;s[k][2]=.1-1/d;}
  if(!c||(c[i]&1)){double ar=(s[1][0]-s[0][0])*(s[2][1]-s[0][1])-(s[2][0]-s[0][0])*(s[1][1]-s[0][1]);if(ar>0)continue;}
  for(int k=1;k+1<m;k++){double a[3][3];memcpy(a[0],s[0],24);memcpy(a[1],s[k],24);memcpy(a[2],s[k+1],24);tri((const double(*)[3])a,zb);}}}
void mk(int s,const float*p,int n){mkim(&im[s<0?1024:s],p,n);}
static inline int box(int(*I)[PW+1],int x0,int y0,int x1,int y1){return I[y1][x1]-I[y0][x1]-I[y1][x0]+I[y0][x0];}
// D: n*4 x,y,z,yaw ; st model; jm mask of allowed mains. out: score, yaw,pit, main, clr[6], tot[6]

static __thread short JC[6][PH+1][PW+1];static __thread unsigned char UM[6][PH][PW];
static inline int bxc(int i,const int*b,int x0,int y0,int x1,int y1){if(x0<b[0])x0=b[0];if(y0<b[1])y0=b[1];if(x1>b[2])x1=b[2];if(y1>b[3])y1=b[3];if(x0>=x1||y0>=y1)return 0;return JC[i][y1][x1]-JC[i][y0][x1]-JC[i][y1][x0]+JC[i][y0][x0];}
double panoc(const double*E,int n,const double*D,const int*st,int jm,double*out){double cx=0,cy=0,cz=0,w=0;for(int i=0;i<n;i++){double a=D[4*i]-E[0],b=D[4*i+2]-E[2],q=1/(a*a+b*b);cx+=q*D[4*i];cy+=q*(D[4*i+1]+70);cz+=q*D[4*i+2];w+=q;}cx=cx/w-E[0];cy=cy/w-E[1];cz=cz/w-E[2];
 double yaw=atan2(cx,cz),pit=atan2(cy,hypot(cx,cz)),c=cos(yaw),s=sin(yaw),cp=cos(pit),sp=sin(pit),F[9]={-c,0,s,-sp*s,cp,-sp*c,cp*s,sp,cp*c};int tot[6],bb[6][4];int U0=PW,V0=PH,U1=0,V1=0;
 for(int i=0;i<n;i++){double dx=D[4*i]-E[0],dy=D[4*i+1]+75-E[1],dz=D[4*i+2]-E[2],a=F[0]*dx+F[2]*dz,b=F[3]*dx+F[4]*dy+F[5]*dz,d=F[6]*dx+F[7]*dy+F[8]*dz;if(d<70){bb[i][0]=0;bb[i][1]=0;bb[i][2]=PW;bb[i][3]=PH;}else{double r=FO*110/(d-50),u=PW/2+FO*a/d,v=PH/2-FO*b/d;bb[i][0]=fmax(0,u-r);bb[i][1]=fmax(0,v-r);bb[i][2]=fmin(PW,u+r+1);bb[i][3]=fmin(PH,v+r+1);if(bb[i][2]<=bb[i][0]||bb[i][3]<=bb[i][1])bb[i][0]=bb[i][1]=bb[i][2]=bb[i][3]=0;}
  if(bb[i][2]>bb[i][0]){if(bb[i][0]<U0)U0=bb[i][0];if(bb[i][1]<V0)V0=bb[i][1];if(bb[i][2]>U1)U1=bb[i][2];if(bb[i][3]>V1)V1=bb[i][3];}}
 for(int y=V0;y<V1;y++)for(int x=U0;x<U1;x++){Z0[y][x]=9;ID[y][x]=-1;ZM[y][x]=9;}
 for(int i=0;i<n;i++){int*b=bb[i];tot[i]=0;if(b[2]<=b[0])continue;double R[2]={cos(D[4*i+3]),sin(D[4*i+3])};drawm(&im[st[i]],MS[st[i]],0,R,D+4*i,E,F,ZM);int t=0;for(int y=b[1];y<b[3];y++){float*zm=ZM[y],*z0=Z0[y];signed char*id=ID[y];unsigned char*um=UM[i][y];for(int x=b[0];x<b[2];x++){um[x]=zm[x]<8;t+=um[x];int l=zm[x]<z0[x];z0[x]=l?zm[x]:z0[x];id[x]=l?i:id[x];zm[x]=9;}}tot[i]=t;}
 for(int i=0;i<n;i++){int*b=bb[i];if(!tot[i])continue;memset(&JC[i][b[1]][b[0]],0,2*(b[2]-b[0]+1));for(int y=b[1];y<b[3];y++){int q=0;JC[i][y+1][b[0]]=0;for(int x=b[0];x<b[2];x++){q+=ID[y][x]==i;JC[i][y+1][x+1]=JC[i][y][x+1]+q;}}}
 double B=-1;int bx=0,by=0,bm=0;float VT[6][24*32+1];
 for(int m=0;m<n;m++)if((jm>>m&1)&&tot[m]>=1){int*b=bb[m];int hx=0,hy=0;double Bm=-1;for(int pass=0;pass<2;pass++){int X0=pass?hx-1:b[0]-17,X1=pass?hx+1:b[2]-15,Y0=pass?hy-1:b[1]-13,Y1=pass?hy+1:b[3]-11,S=pass?1:2;if(X0<0)X0=0;if(Y0<0)Y0=0;if(X1>PW-32)X1=PW-32;if(Y1>PH-24)Y1=PH-24;
   for(int y=Y0;y<=Y1;y+=S)for(int x=X0;x<=X1;x+=S){int cx_=x+15,cy_=y+11,hit=0;for(int u=0;u<2;u++)for(int v=0;v<2;v++){int a=cx_+u,e=cy_+v;if(a>=b[0]&&a<b[2]&&e>=b[1]&&e<b[3]&&UM[m][e][a])hit=1;}if(!hit)continue;double sum=2400;int bad=0;for(int k=0;k<n;k++){int i=k?(k<=m?k-1:k):m;if(tot[i]<1)continue;int p=bxc(i,b=bb[i],x,y,x+32,y+24);double vm=(double)p/tot[i];if(!k&&vm<.62){bad=1;break;}if(p<1)continue;double v=(.2+.8*((p>192?768:4*p)-4)/764)*vm*1000;sum+=k?v:2*v;}b=bb[m];if(!bad&&sum>Bm){Bm=sum;hx=x;hy=y;}}if(Bm<0)break;}
  if(Bm>B){B=Bm;bx=hx;by=hy;bm=m;}}
 if(B<0)return 0;double px=(bx+16-PW/2)/FO,py=-(by+12-PH/2)/FO;double d[3]={F[0]*px+F[3]*py+F[6],F[1]*px+F[4]*py+F[7],F[2]*px+F[5]*py+F[8]};out[0]=B;out[1]=atan2(d[0],d[2]);out[2]=atan2(d[1],hypot(d[0],d[2]));out[3]=bm;for(int i=0;i<n;i++){out[4+i]=tot[i]?bxc(i,bb[i],bx,by,bx+32,by+24):0;out[10+i]=tot[i];}return B;}
#include <time.h>
static double now(){struct timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return t.tv_sec+t.tv_nsec*1e-9;}
static uint64_t rs;static double U(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return (rs>>11)*(1./9007199254740992.);}
static double G(){return sqrt(-2*log(U()+1e-300))*cos(2*M_PI*U());}
static short MID[10][101];void setmid(const short*m){memcpy(MID,m,sizeof MID);}
static const int ANM[9]={0,3,8,4,0,9,0,3,9};
static double THR=0;static double bound(const SM*s,const double*E){double S=0,m=0;for(int i=0;i<s->n;i++){const CH*c=&s->c[i];double dx=c->x-E[0],dz=c->z-E[2],t=4.3e7/(dx*dx+dz*dz);if(t>768)t=768;double v=200+800*t/768;S+=v;if(c->st==2&&v>m)m=v;}return m?S+m+2400:0;}
static double PENW=1;void setpen(double w){PENW=w;}
static double apen(const SM*s,const double*E){double c=0;for(int k=0;k<s->na;k++){const AP*a=&s->a[k];if(!a->on)continue;double d0=a->p[0]-E[0],d1=a->p[1]-E[1],d2=a->p[2]-E[2],h=sqrt(d0*d0+d2*d2),b=atan2(d0,d2),el=atan2(d1,h),r=11/h,A=30*(340/h)*(340/h),best=0;for(int i=0;i<s->n;i++){const CH*m=&s->c[i];double x=m->x-E[0],y=m->y-E[1],z=m->z-E[2],H=sqrt(x*x+z*z),db=fabs(remainder(atan2(x,z)-b,2*M_PI));if(H<=h+(m->st==2?16:11)){if(db<24/H&&atan2(y,H)<el&&el<atan2(y+80,H)){if(H<=h)best=0;break;}continue;}double o=(26/H+r-db)/(2*r),v=(el+r-atan2(y,H))/(2*r);o=o<0?0:o>1?1:o;v=v<0?0:v>1?1:v;if(el>=atan2(y+85,H))v=0;double q=A*o*v*2*(m->st==2?2:1);if(q>best)best=q;}c+=best;}return c*PENW;}
static double score(const SM*s,double*o){double E_[3];eyep(s->p-.0008,E_);{double b=bound(s,E_);if(b<=0||b<THR)return 0;}int jm=0,st[6];double D[24];for(int i=0;i<s->n;i++){const CH*c=&s->c[i];if(c->st==2)jm|=1<<i;D[4*i]=c->x;D[4*i+1]=c->y;D[4*i+2]=c->z;D[4*i+3]=c->yaw;int t=(int)(c->at+.5);if(t>100)t=100;if(t<0)t=0;st[i]=MID[ANM[c->st]][t];}if(!jm)return 0;double v_=panoc(E_,s->n,D,st,jm,o);if(v_>0&&(THR<=0||v_>THR)){v_-=apen(s,E_);if(v_<1)v_=1;}return v_;}
#define MK_ 14
typedef struct{int k;double a[MK_][3];}PLN;static double Y0_=0;static int L0=0;void sety0(double y,int lo){Y0_=y;L0=lo;}static int need(double y,double p,double y1,double p1){double d=fabs(p1-p);return d<.004?0:8+(int)(d/TR);}
static long NE,NP;
static const double PMT[4][35]={{-0.2096,-0.2096,-0.2064,-0.2022,-0.1978,-0.1934,-0.1890,-0.1846,-0.1803,-0.1759,-0.1716,-0.1870,-0.2041,-0.2229,-0.2423,-0.2609,-0.2793,-0.2977,-0.3163,-0.3356,-0.3560,-0.3740,-0.3878,-0.3987,-0.4006,-0.4026,-0.4047,-0.4068,-0.4089,-0.4109,-0.4130,-0.4151,-0.4171,-0.4191,-0.4198},{-0.2655,-0.2655,-0.2628,-0.2592,-0.2558,-0.2526,-0.2492,-0.2455,-0.2420,-0.2388,-0.2403,-0.2510,-0.2639,-0.2799,-0.2954,-0.3099,-0.3247,-0.3401,-0.3556,-0.3715,-0.3871,-0.4013,-0.4150,-0.4182,-0.4213,-0.4230,-0.4247,-0.4263,-0.4280,-0.4297,-0.4313,-0.4325,-0.4336,-0.4352,-0.4368},{-0.2680,-0.2680,-0.2684,-0.2691,-0.2669,-0.2639,-0.2607,-0.2573,-0.2542,-0.2512,-0.2535,-0.2627,-0.2746,-0.2892,-0.3034,-0.3174,-0.3316,-0.3464,-0.3614,-0.3769,-0.3919,-0.4062,-0.4169,-0.4222,-0.4264,-0.4280,-0.4295,-0.4310,-0.4327,-0.4349,-0.4367,-0.4381,-0.4396,-0.4411,-0.4420},{-0.6223,-0.6223,-0.6223,-0.6215,-0.6168,-0.6151,-0.6164,-0.6182,-0.6200,-0.6218,-0.6208,-0.6163,-0.6049,-0.5921,-0.5800,-0.5711,-0.5601,-0.5486,-0.5392,-0.5293,-0.5194,-0.5115,-0.5050,-0.5003,-0.4981,-0.4970,-0.4971,-0.4964,-0.4954,-0.4942,-0.4933,-0.4926,-0.4918,-0.4904,-0.4888}};
static double PMX=.0;void setpmx(double x){PMX=x;}
static double lowE(double p,double y){static const double P1[7]={4.4871,4.5296,4.5836,4.6338,4.6780,4.7285,4.7845},V1[7]={-.539,-.496,-.446,-.388,-.324,-.288,-.328},P2[7]={4.4895,4.5337,4.5945,4.6567,4.7292,4.8215,5},V2[7]={-.58,-.5,-.399,-.278,-.19,-.401,-.401};double a[2];for(int k=0;k<2;k++){const double*P=k?P2:P1,*V=k?V2:V1;if(p<=P[0]){a[k]=V[0];continue;}int i=0;while(i<5&&p>P[i+1])i++;double u=(p-P[i])/(P[i+1]-P[i]);if(u>1)u=1;a[k]=V[i]+u*(V[i+1]-V[i]);}double w=(-1-y)/.5;if(w<0)w=0;if(w>1)w=1;double r=a[0]+w*(a[1]-a[0])+.03;return r<-.39?-.39:r;}
double pmin(double p,double y){if(p<4.70)return lowE(p,y);static const double Y[4]={-1.4,-1.,-.6,.05};double u=(p-4.71)/.005;if(u<0)u=0;if(u>33)u=33;int i=u;u-=i;int j=y<-1?0:y<-.6?1:2;double w=(y-Y[j])/(Y[j+1]-Y[j]);if(w>1)w=1;double a=PMT[j][i]+u*(PMT[j][i+1]-PMT[j][i]),b=PMT[j+1][i]+u*(PMT[j+1][i+1]-PMT[j+1][i]);return a+w*(b-a)+.006+PMX;}
static double PTH_=4.88;void setth(double t){PTH_=t;}
static int thr(SM*s,const double*a){int T=a[0];aimto(s,a[1]);if(T-6>s->T)run(s,T-6-s->T);int w_=0;for(;w_<30&&fabs(s->yw-a[1])>.012;w_++)run(s,1);if(fabs(s->yw-a[1])>.012)return 0;if(T>s->T)run(s,T-s->T);else if(w_)run(s,6);if(EH||s->p>PTH_||fabs(s->yw-a[1])>.012)return 0;double E[3],F[3],cv[3],v[3],r=rate(s);eyep(s->p,E);eyep(s->p+4*r,F);for(int j=0;j<3;j++)cv[j]=(F[j]-E[j])/4;vdir(E,a[1],fmax(a[2],pmin(s->p,a[1])),cv,v);add(s,E,v);return 1;}
static int pneed(double la,double y,int cu){return 26+(cu?18:0)+(int)(fmax(0,fabs(y-la)-.1)/.018);}
static double PLO=4.70,PHI=4.895,PTH=4.88;void setwin(double a,double b,double t){PLO=a;PHI=b;PTH=t;}static int TPK=230;void settpk(int t){TPK=t;}static SM BS;static int STP=18;static double PHY=.12;static int PHD=8;void setph(double y,int d){PHY=y;PHD=d;}
static double evalp(const PLN*P,SM*cs,int from,int tmin,int tmax,int gap,int*bt){EH=0;for(int i=from;i<P->k;i++){cs[i+1]=cs[i];if(!thr(&cs[i+1],P->a[i]))return 0;}
 SM s=cs[P->k];NP++;int T0=s.T,cu;double la=s.yw;{int k0=s.k;aimto(&s,PHY);cu=s.k!=k0;}if(s.dl<PHD)s.dl=PHD;run(&s,28);int pk=s.p<PARK;if(!pk)while(s.p<PLO)run(&s,1);double B=0,o[16];*bt=0;double th=THR;
 #define EV(q) ({double v_=score(&(q),o);if(v_>0){v_-=IDP*(q).idl+15*P->k;int nd=pneed(la,o[1],cu);if((q).T-T0<nd||o[2]<-.385)v_=0;}NE++;v_;})
 SM S1,S2;double q1=0,q2=0,pr=0;SM Pv;int have=0;while(pk?s.T-T0<=TPK:s.p<=PHI){if(B>THR)THR=B;double q=EV(s);if(q>q1){q2=q1;S2=S1;q1=q;S1=s;}else if(q>q2){q2=q;S2=s;}run(&s,STP);}THR=th;
 for(int w=0;w<2;w++){double qw=w?q2:q1;if(qw<=0||(w&&qw<q1-250))break;SM*C0=w?&S2:&S1;if(qw>B){B=qw;BS=*C0;}SM q=*C0;double lb=qw;SM L=*C0;run(&q,6);if(q.p<PHI+.005){double v=EV(q);if(v>lb){lb=v;L=q;}}run(&q,6);if(q.p<PHI+.005){double v=EV(q);if(v>lb){lb=v;L=q;}}q=L;run(&q,3);if(q.p<PHI+.005){double v=EV(q);if(v>lb){lb=v;L=q;}}if(lb>B){B=lb;BS=L;}}*bt=BS.T;if(B<=0)return 0;return B;}
void getbs(SM*o){*o=BS;}void geteye(const SM*s,double*E){eyep(s->p-.0008,E);}int doaim(SM*s,double y){aimto(s,y);return s->cf;}int dothr(SM*s,const double*a){return thr(s,a);}void ctl(SM*s){docturn(s,1);}
double ann(const SM*s0,double*A,int*k,int lo,int tmin,int tmax,int gap,double secs,double t_hot,uint64_t seed,int*bt,double target,double*log_){rs=seed*0x9E3779B97F4A7C15ull+88172645463325252ull;for(int i=0;i<10;i++)U();static SM cs[MK_+1],cn[MK_+1];PLN C,X,B;C.k=*k;memcpy(C.a,A,24*C.k);cs[0]=*s0;cs[0].idl=0;int t;for(int j=0;j<C.k;j++){double l=j?C.a[j-1][0]+fmax(47,need(C.a[j-1][1],C.a[j-1][2],C.a[j][1],C.a[j][2])):L0+need(Y0_,.2,C.a[0][1],C.a[0][2]);if(C.a[j][0]<l)C.a[j][0]=l;}double c=evalp(&C,cs,0,tmin,tmax,gap,&t),b=c;B=C;*bt=t;double t0=now(),el;NE=NP=0;
 while((el=now()-t0)<secs){double f=el/secs,Te=t_hot*(1-f)*(1-f)+3;X=C;int kk;{double r=U();kk=r<.5?X.k-1-(int)(-log(U()+1e-300)*1.2):(int)(U()*X.k);if(kk<0)kk=0;if(kk>=X.k)kk=X.k-1;}int from=kk;double sc=pow(10,-2.6*U()),r=U();
  if(X.k==0||r<.08){if(X.k>=MK_-1)continue;int i=(int)(U()*(X.k+1));for(int j=X.k;j>i;j--)memcpy(X.a[j],X.a[j-1],24);int T=i?X.a[i-1][0]+47+(int)(U()*50):lo+(int)(U()*60);const double*q=X.k?(i<X.k?X.a[i+1>X.k?i:i+1]:X.a[i-1]):0;X.a[i][0]=T;X.a[i][1]=q?q[1]+.25*G():-1.3+U()*1.2;X.a[i][2]=q?q[2]+.15*G():-.5+U();X.k++;from=i;for(int j=i+1;j<X.k;j++)if(X.a[j][0]<X.a[j-1][0]+47)X.a[j][0]=X.a[j-1][0]+47;}
  else if(r<.13&&X.k>1){for(int j=kk;j<X.k-1;j++)memcpy(X.a[j],X.a[j+1],24);X.k--;}
  else if(r<.30){int d=(int)(G()*(4+25*sc))+(U()<.5?1:-1);if(U()<.5)X.a[kk][0]+=d;else for(int j=kk;j<X.k;j++)X.a[j][0]+=d;}
  else{X.a[kk][1]+=.15*sc*G();X.a[kk][2]+=.12*sc*G();if(U()<.2){int j=(int)(U()*X.k);X.a[j][1]+=.1*sc*G();X.a[j][2]+=.1*sc*G();if(j<from)from=j;}}
  int ok=X.a[0][0]>=lo;if(ok&&X.a[0][0]<L0+need(Y0_,.2,X.a[0][1],X.a[0][2]))ok=0;for(int j=0;j<X.k&&ok;j++){if(j&&(X.a[j][0]-X.a[j-1][0]<47||X.a[j][0]-X.a[j-1][0]<need(X.a[j-1][1],X.a[j-1][2],X.a[j][1],X.a[j][2])))ok=0;if(X.a[j][2]<-.39||X.a[j][2]>.55)ok=0;}if(!ok)continue;
  memcpy(cn,cs,sizeof(SM)*(from+1));int tt;THR=c-5*Te;double v=evalp(&X,cn,from,tmin,tmax,gap,&tt);
  if(v>=c||U()<exp((v-c)/Te)){c=v;C=X;memcpy(cs+from,cn+from,sizeof(SM)*(X.k+1-from));if(c>b){b=c;B=C;*bt=tt;}}}
 THR=0;*k=B.k;memcpy(A,B.a,24*B.k);log_[0]=NP;log_[1]=NE;return b;}
double evalx(const SM*s0,const double*A,int k,int tmin,int tmax,int gap,int*bt){STP=4;SM cs[MK_+1];PLN P;P.k=k;memcpy(P.a,A,24*k);cs[0]=*s0;cs[0].idl=0;double r_=evalp(&P,cs,0,tmin,tmax,gap,bt);STP=18;return r_;}
