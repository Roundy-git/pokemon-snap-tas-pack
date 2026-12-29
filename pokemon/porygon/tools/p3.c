#include "emu/rast3.c"
#include <time.h>
static unsigned long long sd; static double U(){sd^=sd<<13;sd^=sd>>7;sd^=sd<<17;return (sd>>11)/9007199254740992.;} static double G(){return sqrt(-2*log(U()+1e-300))*cos(2*M_PI*U());}
#define NR 400
static double RL[NR][2][3],M0,M1; static int nr; void setrail(const double*p,int n,double a,double b){memcpy(RL,p,n*48);nr=n;M0=a;M1=b;}
void eye(double m,double c,double*E){double u=(m-M0)/(M1-M0)*(nr-1);int i=(int)u;if(i<0)i=0;if(i>nr-2)i=nr-2;u-=i;for(int k=0;k<3;k++)E[k]=(1-u)*((1-c)*RL[i][0][k]+c*RL[i][1][k])+u*((1-c)*RL[i+1][0][k]+c*RL[i+1][1][k]);}
static float HG[400][400]; static double GX,GZ,GS; void setg(const float*p,double x,double z,double s){memcpy(HG,p,sizeof HG);GX=x;GZ=z;GS=s;}
static double W3=900; void setw3(double w){W3=w;}
static double gh(double x,double z){int i=(x-GX)/GS+.5,j=(z-GZ)/GS+.5;if(i<0||j<0||i>399||j>399)return -999;return HG[j][i];}
static double DP3[4]; static int ST3; void setp2(double*p,int st){memcpy(DP3,p,32);ST3=st;}
static int EAT0,EATN,SB0,SBN; void setst(int a,int b,int c,int d){EAT0=a;EATN=b;SB0=c;SBN=d;}
static double MLO,MHI,CLO; void setlim(double a,double b,double c){MLO=a;MHI=b;CLO=c;}

static float HB[400][400]; void setg2(const float*p){memcpy(HB,p,sizeof HB);} 
static double gx(int b,double x,double z){int i=(x-GX)/GS+.5,j=(z-GZ)/GS+.5;if(i<0||j<0||i>399||j>399)return -999;return b?HB[j][i]:HG[j][i];}
static double SEP=60; void setsep(double s){SEP=s;}
static int WHO=0; void setwho(int w){WHO=w;} // slot that stands on the islet
double score(const double*q0,int*o,double*r){double E[3],D[12],q[16];int st[3];memcpy(q,q0,128);eye(q[0],q[1],E);*r=0;
 {double h=gx(0==WHO,q[4],q[5]);double a=atan2(q[4]-E[0],q[5]-E[2]),d=hypot(q[4]-E[0],q[5]-E[2]);q[2]+=a;q[3]+=atan2(h+50-E[1],d);}
 for(int i=0;i<3;i++){const double*p=q+4+4*i;double h=gx(i==WHO,p[0],p[1]);if(h<-900||p[3]<0||p[3]>=1)return -9000;D[4*i]=p[0];D[4*i+1]=h;D[4*i+2]=p[1];D[4*i+3]=p[2];st[i]=EAT0+(int)(p[3]*EATN);}
 eval2(E,q[2],q[3],3,st,D,o,0);double z[3],xz[3],v[3];
 for(int i=0;i<3;i++){int*w=o+5*i;int tot=w[1]?w[0]*w[2]/w[1]:w[0]*4,cl=w[3];z[i]=xz[i]=v[i]=0;if(cl<4||!tot)continue;double f=.2+.8*(fmin(cl,768)-4)/764;v[i]=fmin(1,(double)cl/tot);z[i]=f*v[i]*1000;xz[i]=10*floor((10*floor((f*1000+5)/10)*v[i]+5)/10);}
 double pen=0;if(!o[4])pen+=400;if(v[0]<.65)pen+=600;for(int i=1;i<3;i++)if(o[5*i+4]&&o[5*i+3]>=o[3]&&v[i]>=.65)pen+=100+o[5*i+3]-o[3];
 for(int i=0;i<3;i++)for(int j=0;j<i;j++){double dd=hypot(D[4*i]-D[4*j],D[4*i+2]-D[4*j+2]);if(dd<SEP)pen+=20*(SEP-dd);}
 if(!pen)*r=2800+2*xz[0]+xz[1]+xz[2]; return 2800+2*z[0]+z[1]+z[2]-pen;}
static float HF[400][400];void setf(const float*p){memcpy(HF,p,sizeof HF);}
static double los(const double*E,double x,double z,double h){double t=0;for(int k=1;k<20;k++){double u=k/20.*.93,X=E[0]+u*(x-E[0]),Z=E[2]+u*(z-E[2]);int i=(X-GX)/GS+.5,j=(Z-GZ)/GS+.5;if(i<0||j<0||i>399||j>399)continue;double y=E[1]+u*(h+45-E[1]);t=fmax(t,(HF[j][i]-y)/u);}return fmin(1,t/45);}
static double AN(double a){while(a>M_PI)a-=2*M_PI;while(a<-M_PI)a+=2*M_PI;return a;}
static double offp(const double*q){double E[3],t=0,e0=0;eye(q[0],q[1],E);double y=q[2]+atan2(q[4]-E[0],q[5]-E[2]);for(int i=0;i<3;i++){double a=fabs(AN(atan2(q[4+4*i]-E[0],q[5+4*i]-E[2])-y));t+=fmax(0,a-.27)*4000;double h=gx(i==WHO,q[4+4*i],q[5+4*i])+50,d=hypot(q[4+4*i]-E[0],q[5+4*i]-E[2]);double e=atan2(h-E[1],d);if(!i)e0=e+q[3];t+=fmax(0,fabs(e-e0)-.2)*4000;}return t;}
static double prox(const double*q){double E[3],a[3],d[3],el[3],s=0;eye(q[0],q[1],E);double y=q[2]+atan2(q[4]-E[0],q[5]-E[2]);for(int i=0;i<3;i++){if(gx(i==WHO,q[4+4*i],q[5+4*i])<-900)return -1e9;a[i]=AN(atan2(q[4+4*i]-E[0],q[5+4*i]-E[2])-y);d[i]=hypot(q[4+4*i]-E[0],q[5+4*i]-E[2]);double v=fmin(1,pow(385/d[i],2));double w=55/d[i];double off=(fabs(a[i])+w-.343)/(2*w);if(off>0)v*=fmax(0,1-off);for(int j=0;j<i;j++)if(hypot(q[4+4*i]-q[4+4*j],q[5+4*i]-q[5+4*j])<SEP)s-=3;{double h=gx(i==WHO,q[4+4*i],q[5+4*i]);el[i]=atan2(h+50-E[1],d[i]);double w2=50/d[i],o2=(fabs(el[i]-el[0]-q[3])+w2-.262)/(2*w2);if(o2>0)v*=fmax(0,1-o2);v*=1-los(E,q[4+4*i],q[5+4*i],h);}s+=(i?1:2)*v;}
 for(int i=0;i<3;i++)for(int j=0;j<3;j++)if(d[j]<d[i]){double ov=(55/d[i]+55/d[j]-fabs(a[i]-a[j]))/(110/d[i]);double o3=(50/d[i]+50/d[j]-fabs(el[i]-el[j]))/(100/d[i]);if(ov>0&&o3>0)s-=(i?1:2)*fmin(1,ov)*fmin(1,o3);}
 return s;}
static double SC(const double*q,int*o,double*r){double s=score(q,o,r);return s<-5000?s:s-offp(q);}
int search(unsigned long long seed,double secs,int it,double*out,int cap){sd=seed*7919+12345;for(int i=0;i<20;i++)U();struct timespec t0,t;clock_gettime(CLOCK_MONOTONIC,&t0);int n=0,o[15];double r;
 static const double sg[16]={.02,.1,.03,.03,40,40,.6,.15,40,40,.6,.15,40,40,.6,.15};
 while(n<cap){clock_gettime(CLOCK_MONOTONIC,&t);if(t.tv_sec-t0.tv_sec>secs)break;double b[16],c[16],B=-1e9;
  double PB=-1e9;static double LG[2][4]={{2200,2552,2170,2800},{2340,3400,2856,3400}};
  for(int k=0;k<150000;k++){double q[16];if(PB>-10&&U()<.7){memcpy(q,b,128);q[0]+=.01*G();q[1]+=.1*G();q[0]=fmin(MHI,fmax(MLO,q[0]));q[1]=fmin(1,fmax(CLO,q[1]));q[2]+=.02*G();for(int i=0;i<3;i++)if(U()<.5){q[4+4*i]+=40*G();q[5+4*i]+=40*G();}}
   else{q[0]=MLO+(MHI-MLO)*U();q[1]=CLO+(1-CLO)*U();for(int i=0;i<3;i++){double*l=LG[i==WHO];q[4+4*i]=l[0]+(l[1]-l[0])*U();q[5+4*i]=l[2]+(l[3]-l[2])*U();}q[2]=.05*G();q[3]=.05*G();}
   q[2]=fmax(-.12,fmin(.12,q[2]));q[3]=fmax(-.12,fmin(.15,q[3]+.02*G()));for(int i=0;i<3;i++){q[6+4*i]=0;q[7+4*i]=0;}double s=prox(q);if(s>PB){PB=s;memcpy(b,q,128);}}
  double b0[16];memcpy(b0,b,128);for(int k=0;k<40;k++){double q[16];memcpy(q,b0,128);for(int i=0;i<3;i++){q[6+4*i]=2*M_PI*U();q[7+4*i]=U();}q[3]+=.01*G();double s=SC(q,o,&r);if(s>B){B=s;memcpy(b,q,128);}}
  if(B<-5000)continue;memcpy(c,b,128);double C=B;
  for(int i=0;i<it;i++){double z[16],k=pow(10,-2*U());memcpy(z,c,128);for(int j=0;j<16;j++)if(U()<.3)z[j]+=sg[j]*k*G();z[0]=fmin(MHI,fmax(MLO,z[0]));z[1]=fmin(1,fmax(CLO,z[1]));for(int j=7;j<16;j+=4){z[j]-=floor(z[j]);if(z[j]>=1)z[j]=.999;}
   double s=SC(z,o,&r);if(s>C||U()<exp((s-C)/(40.*(1-(double)i/it)+.05))){C=s;memcpy(c,z,128);if(s>B){B=s;memcpy(b,z,128);}}}
  score(b,o,&r);double*w=out+24*n++;memcpy(w,b,128);w[16]=B;w[17]=r;(void)0;for(int j=0;j<3;j++){w[18+2*j]=o[5*j+3];w[19+2*j]=o[5*j+2];}}
 return n;}
