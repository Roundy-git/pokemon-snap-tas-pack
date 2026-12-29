#include "rast_bf.c"
#include <stdio.h>
#include "it.c"
#include <time.h>
static double RL[4096][5]; static int NR; // blk1-relative path q (0..2), x0,z0,x1,z1
void setrail(const double*r,int n){NR=n;memcpy(RL,r,n*40);}
static void rail(double q,double lat,double*x,double*z){double f=q/2*(NR-1);if(f<0)f=0;if(f>NR-1.001)f=NR-1.001;int i=f;f-=i;double a[4];for(int k=0;k<4;k++)a[k]=RL[i][k+1]*(1-f)+RL[i+1][k+1]*f;*x=a[0]+(a[2]-a[0])*lat;*z=a[1]+(a[3]-a[1])*lat;}
static double PT[3][4][2]; void setpts(const double*p){memcpy(PT,p,sizeof PT);}
static int IDT[3][140]; void setid(int a,int t,int i){IDT[a][t]=i;}
static double DI(double a,double b,double c,double d){return hypot(a-c,b-d);}
// v: 0 q,1 lat,2 eyey,3 yaw,4 pit,5 u, 6 mx,7 mz,8 mt,9 myaw, 10.. j:(idx,t,yaw)x3
#define NV 19
static uint64_t S; static double rnd(){S^=S<<13;S^=S>>7;S^=S<<17;return (S>>11)*(1./9007199254740992.);}
static double gau(){return sqrt(-2*log(rnd()+1e-300))*cos(6.283185307*rnd());}
static int ORD=0; void setord(int o){ORD=o;}
static int FY=0;static double YW[4];void fixyaw(int f,const double*y){FY=f;if(y)memcpy(YW,y,32);}
static double UMAX=.00173,PMAX=.785,QMAX=1.95; void setlim(double a,double b,double c){UMAX=a;PMAX=b;QMAX=c;}
static int NJ=3,MP=1200,MA=2; void setcfg(int pose,int anim){MP=pose;MA=anim;}
static int TIE=-1;static double OB=6,OC=-1.4; void settie(int i,double b,double c){TIE=i;OB=b;OC=c;}
int geo(const double*v0,double*E,double*D,int*st){ double v[NV];memcpy(v,v0,sizeof v); if(TIE==8){v[10]=2;v[13]=v[16]=3;double Tp=1394+v[11]/.35;v[2]=100+15*cos(6.283185307*(Tp-1502)/240);v[14]=v[11]-1.4;v[17]=v[11]-8.75;}else if(TIE==9){v[10]=2;v[13]=v[16]=3;v[17]=v[14]+OC;}else if(TIE>=0){v[10]=v[13]=v[16]=TIE;v[14]=v[11]+OB;v[17]=v[11]+OC;}
  if(FY){v[9]=YW[0];v[12]=YW[1];v[15]=YW[2];v[18]=YW[3];}
  if(ORD){double A=235*(int)v[10]+v[11]/.35+162,B=235*(int)v[13]+v[14]/.35+144,CC=235*(int)v[16]+v[17]/.35+168; if(CC<B-2||B<A-2) return 10;}
  double x,z; rail(v[0],v[1],&x,&z); E[0]=x;E[1]=v[2];E[2]=z;
  if(v[0]<0||v[0]>QMAX||v[1]<0||v[1]>1||v[2]<85.2||v[2]>114.8||v[4]>PMAX||v[4]<-.39||v[5]<0||v[5]>UMAX) return 1;
  double L[3]={57,57,66},SP[3]={.35,.6,.4};
  if(v[8]<0||v[8]>L[MA]-1.5) return 2;
  double tau=v[8]/SP[MA],cx,cz; rail(v[0]-v[5]*tau,v[1],&cx,&cz); if(DI(cx,cz,v[6],v[7])<505) return 3;
  double h,n[3]; if(gnd(v[6],v[7],&h,n)!=0x337FB2) return 4; if(DI(x,z,v[6],v[7])<115) return 5;
  D[0]=v[6];D[1]=h+12;D[2]=v[7];D[3]=v[9];st[0]=IDT[MA][(int)(v[8]*2+.5)];
  for(int j=0;j<3;j++){ const double*w=v+10+3*j; int i=w[0]; if(i<0||i>3) return 6; if(w[1]<0||w[1]>55.5) return 7;
    int pv=i?i-1:0; rail(v[0]-v[5]*w[1]/.35,v[1],&cx,&cz); if(DI(cx,cz,PT[j][pv][0],PT[j][pv][1])<503) return 8;
    if(DI(x,z,PT[j][i][0],PT[j][i][1])<115) return 9;
    D[4*j+4]=PT[j][i][0];D[4*j+5]=0;D[4*j+6]=PT[j][i][1];D[4*j+7]=w[2];st[j+1]=IDT[0][(int)(w[1]*2+.5)]; }
  return 0;}
double score(const double*v,int*o,int verbose){
  double E[3],D[16];int st[4]; if(geo(v,E,D,st)) return -1;
  eval2(E,v[3],v[4],4,st,D,o,0);
  double f[4],pt[4];int c=-1,bc=-1; double s=0;
  for(int i=0;i<4;i++){int*q=o+5*i;double tot=q[1]?(double)q[0]*q[2]/q[1]:q[0]*4.; if(tot<q[2])tot=q[2]; int cl=q[3]; f[i]=cl>=4?200+800.*((cl>768?768:cl)-4)/764:0; pt[i]=tot>0?fmin(1,cl/tot):0; if(q[4]&&pt[i]>=.65&&cl>bc){bc=cl;c=i;}}
  if(c!=0){ // guide: partial credit
    s=f[0]*pt[0]*.5; for(int i=1;i<4;i++) s+=f[i]*pt[i]*.3; return s; }
  s=2*(f[0]*pt[0]+MP); for(int i=1;i<4;i++) s+=f[i]*pt[i]; return s;}
double anneal(uint64_t seed,double secs,double*best,const double*init){
  S=seed*0x9E3779B97F4A7C15ull+88172645463325252ull; for(int i=0;i<9;i++)rnd(); double v[NV],w[NV],cur=-1,bs=-1;int o[20]; clock_t t0=clock();
  double lo[NV]={0,0,86,-3.14159,-.1,0,0,0,10,-3.14159},sg[NV]={.03,.08,6,.08,.05,.0002,40,40,2,.6,0,2,.6,0,2,.6,0,2,.6};
  if(init){memcpy(v,init,sizeof v);cur=score(v,o,0);}
  while(cur<0||(!init&&cur<150)){
    if((clock()-t0)>secs*CLOCKS_PER_SEC)return -1;
    v[0]=rnd()*1.4;v[1]=rnd();v[2]=86+28*rnd();v[4]=rnd()*PMAX;v[5]=UMAX*rnd();v[8]=8+50*rnd();v[9]=6.283*rnd();double b=rnd()<.6?3:-1;
    for(int j=0;j<3;j++){v[10+3*j]=b<0?(int)(4*rnd()):3;v[11+3*j]=8+42*rnd();v[12+3*j]=6.283*rnd();}
    int j=3*rnd(); double x,z;rail(v[0],v[1],&x,&z); int i=v[10+3*j]; v[3]=atan2(PT[j][i][0]-x,PT[j][i][1]-z)+.3*gau(); double r=150+500*rnd(),a=v[3]+.3*gau(); v[6]=x+r*sin(a);v[7]=z+r*cos(a);
    cur=score(v,o,0);}
  bs=cur;memcpy(best,v,sizeof v); double t; long n=0;
  while((t=(double)(clock()-t0)/CLOCKS_PER_SEC/secs)<1){ double T=init?8*(1-t)+.5:150*pow(.01,t);
   for(int k=0;k<50;k++){ n++; memcpy(w,v,sizeof v); double sc=pow(10,-1.6*rnd()); int m=1+(int)(3*rnd());
    while(m--){int i=(int)(NV*rnd()); if(i==5){w[5]=rnd()<.3?UMAX*rnd():w[5]+sg[5]*gau();} else if(i>=10&&(i-10)%3==0){ if(rnd()<.1){ w[i]=(int)(4*rnd()); } else if(rnd()<.5){w[i+1]=5+48*rnd();} else w[i+2]=6.283*rnd(); } else w[i]+=sg[i]*sc*gau()*(i==6||i==7?1:1);}
    if(rnd()<.15){ double x0,z0,x1,z1;rail(v[0],v[1],&x0,&z0);rail(w[0],w[1],&x1,&z1);w[6]+=x1-x0;w[7]+=z1-z0;}
    if(rnd()<.35){ double x0,z0,x1,z1;w[0]=v[0]+.04*sc*gau()*2;w[1]=v[1]+.15*sc*gau()*2;rail(v[0],v[1],&x0,&z0);rail(w[0],w[1],&x1,&z1);
      int j=(int)(4*rnd());double tx,tz;if(j<3){int i=w[10+3*j];tx=PT[j][i][0];tz=PT[j][i][1];}else{tx=v[6];tz=v[7];}
      double a0=atan2(tx-x0,tz-z0),a1=atan2(tx-x1,tz-z1),d0=hypot(tx-x0,tz-z0),d1=hypot(tx-x1,tz-z1);w[3]=v[3]+a1-a0;
      if(j<3&&rnd()<.7){double c=cos(a1-a0),sn=sin(a1-a0),rx=v[6]-x0,rz=v[7]-z0,k=d1/d0;w[6]=x1+k*(rx*c+rz*sn);w[7]=z1+k*(rz*c-rx*sn);} }
    double s=score(w,o,0); if(s<0)continue; if(s>=cur||rnd()<exp((s-cur)/T)){memcpy(v,w,sizeof v);cur=s;if(s>bs){bs=s;memcpy(best,v,sizeof v);}}}}
  return bs;}
