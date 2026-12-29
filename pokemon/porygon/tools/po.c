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
// q: m c yaw pit | x z yw s(0..1) | x z yw s
double score(const double*q,int*o,double*r){double E[3],D[12];int st[3];eye(q[0],q[1],E);*r=0;
 for(int i=0;i<2;i++){const double*p=q+4+4*i;double h=gh(p[0],p[1]);if(h<-900)return -9000;D[4*i]=p[0];D[4*i+1]=h;D[4*i+2]=p[1];D[4*i+3]=p[2];}
 st[0]=EAT0+(int)(q[7]*EATN);st[1]=SB0+(int)(q[11]*SBN);if(q[7]<0||q[7]>=1||q[11]<0||q[11]>=1)return -9000;memcpy(D+8,DP3,32);st[2]=ST3;
 eval2(E,q[2],q[3],3,st,D,o,0);double z[3],xz[3],v[3];
 for(int i=0;i<3;i++){int*w=o+5*i;int tot=w[1]?w[0]*w[2]/w[1]:w[0]*4,cl=w[3];z[i]=xz[i]=v[i]=0;if(cl<4||!tot)continue;double f=.2+.8*(fmin(cl,768)-4)/764;v[i]=fmin(1,(double)cl/tot);z[i]=f*v[i]*1000;xz[i]=10*floor((10*floor((f*1000+5)/10)*v[i]+5)/10);}
 double pen=0;if(!o[4])pen+=400;if(v[0]<.65)pen+=600;if(o[9]&&o[8]>=o[3]&&v[1]>=.65)pen+=100+o[8]-o[3];double dd=hypot(q[4]-q[8],q[5]-q[9]);if(dd<20)pen+=20*(20-dd);
 // small third: reward approach
 double s3=z[2]; if(o[13]<8){double e=atan2(D[8]-E[0],D[10]-E[2])-q[2];e=fabs(e)-.3;s3=-W3*(1+(e>0?4*e:0)+(8-o[13])*.05);}
 if(!pen)*r=2800+2*xz[0]+xz[1]+xz[2]; return 2800+2*z[0]+z[1]+s3-pen;}
int search(unsigned long long seed,double secs,int it,double*out,int cap){sd=seed*7919+12345;for(int i=0;i<20;i++)U();struct timespec t0,t;clock_gettime(CLOCK_MONOTONIC,&t0);int n=0,o[15];double r;
 static const double sg[12]={.02,.1,.05,.05,25,25,.6,.1,25,25,.6,.15};
 while(n<cap){clock_gettime(CLOCK_MONOTONIC,&t);if(t.tv_sec-t0.tv_sec>secs)break;double b[12],c[12],B=-1e9;
  for(int k=0;k<300;k++){double q[12];q[0]=MLO+(MHI-MLO)*U();q[1]=CLO+(1-CLO)*U();double E[3];eye(q[0],q[1],E);double pb=atan2(DP3[0]-E[0],DP3[2]-E[2]);q[2]=pb-.32+.1*G();q[3]=-.08+.06*G();
   for(int i=0;i<2;i++){double a=q[2]+(i?.2:0)+.12*G(),d=300+200*U();q[4+4*i]=E[0]+d*sin(a);q[5+4*i]=E[2]+d*cos(a);q[6+4*i]=2*M_PI*U();q[7+4*i]=U();}
   double s=score(q,o,&r);if(s>B){B=s;memcpy(b,q,96);}}
  if(B<-5000)continue;memcpy(c,b,96);double C=B;
  for(int i=0;i<it;i++){double z[12],k=pow(10,-2*U());memcpy(z,c,96);for(int j=0;j<12;j++)if(U()<.35)z[j]+=sg[j]*k*G();z[0]=fmin(MHI,fmax(MLO,z[0]));z[1]=fmin(1,fmax(CLO,z[1]));for(int j=7;j<12;j+=4){z[j]-=floor(z[j]);if(z[j]>=1)z[j]=.999;}
   double s=score(z,o,&r);if(s>C||U()<exp((s-C)/(25.*(1-(double)i/it)+.05))){C=s;memcpy(c,z,96);if(s>B){B=s;memcpy(b,z,96);}}}
  score(b,o,&r);double*w=out+20*n++;memcpy(w,b,96);w[12]=B;w[13]=r;for(int j=0;j<3;j++){w[14+2*j]=o[5*j+3];w[15+2*j]=o[5*j+2];}}
 return n;}
