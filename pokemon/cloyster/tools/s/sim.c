#include "rast_bf.c"
#include <stdint.h>
#include <stdio.h>
#include <time.h>
static double RL[4096][6];static int NR;static double Q0,Q1; /* x0 z0 x1 z1 tdash _ */
void setrail(const double*r,int n,double a,double b){NR=n;memcpy(RL,r,n*48);Q0=a;Q1=b;}
static void rail(double q,double lat,double*x,double*z,double*t){double f=(q-Q0)/(Q1-Q0)*(NR-1);if(f<0)f=0;if(f>NR-1.001)f=NR-1.001;int i=f;f-=i;double a[5];for(int k=0;k<5;k++)a[k]=RL[i][k]*(1-f)+RL[i+1][k]*f;*x=a[0]+(a[2]-a[0])*lat;*z=a[1]+(a[3]-a[1])*lat;*t=a[4];}
static double PT[4][520][3];void setpath(int i,const double*p){memcpy(PT[i],p,sizeof PT[i]);}
static double KM[3]={0,120,56},TT3=0,FY[3]={-1,-1,-1};void setcon(double a,double b,double c){TT3=a;KM[1]=b;KM[2]=c;}
static int YM=0;void setym(int m){YM=m;} /* bit i: mon i yaw locked to 3deg*k */
static double QHI=4.95,QLO=4.3,LHI=1,D0=200;void setlim(double a,double b,double c){QLO=a;QHI=b;LHI=c;}
#define NV 11
/* v:0 q,1 lat,2 ey,3 yaw,4 pit,5-7 k1..k3, 8-10 yaw1..3 */
static uint64_t S;static double rnd(){S^=S<<13;S^=S>>7;S^=S<<17;return(S>>11)*(1./9007199254740992.);}
static double gau(){return sqrt(-2*log(rnd()+1e-300))*cos(6.283185307*rnd());}
int geo(const double*v,double*E,double*D,int*st){double t;rail(v[0],v[1],E,E+2,&t);E[1]=v[2];
 if(v[0]<QLO||v[0]>QHI||v[1]<0||v[1]>LHI||v[2]<85.2||v[2]>114.8||v[4]>.785||v[4]<-.39)return 1;
 if(v[7]<t-TT3||v[6]-v[7]<KM[1]||v[5]-v[6]<KM[2]||v[5]>484||v[6]>431||v[7]>428)return 2;
 for(int i=0;i<3;i++){double k=v[5+i];int a=k;double f=k-a;for(int j=0;j<3;j++)D[4*i+j]=PT[i][a][j]*(1-f)+PT[i][a+1][j]*f;D[4*i+3]=(YM>>i&1)?k*M_PI/60:v[8+i];
  double at=fmod(.8*k,59.);st[i]=(int)(at*2+.5);
  if(hypot(D[4*i]-E[0],D[4*i+2]-E[2])<D0&&fabs(D[4*i+1]-E[1])<200)return 3;}
 return 0;}
static int pose(double yaw,double cy){double f=yaw-cy-M_PI;f=fabs(remainder(f,2*M_PI));int b=f*180/M_PI/15;static int T[12]={1000,750,800,750,750,800,1000,350,200,100,50,10};return T[b>11?11:b];}
double fin(int n,const int*o,const double*D,double cy,int*mi){double f[4],pt[4];int c=-1,bc=-1;for(int i=0;i<n;i++){const int*q=o+5*i;double tot=q[1]?(double)(q[0]*q[2]/q[1]):q[0]*4.;int cl=q[3];f[i]=cl>=4?200+800.*((cl>768?768:cl)-4)/764:0;pt[i]=tot>0?fmin(1,cl/tot):0;if(q[4]&&cl>bc){bc=cl;c=i;}}
 double s=0;*mi=c;if(c<0||pt[c]<.6){for(int i=0;i<n;i++)s+=f[i]*pt[i]*.4;return s;}
 s=2*(f[c]*pt[c]+pose(D[4*c+3],cy));for(int i=0;i<n;i++)if(i!=c)s+=f[i]*pt[i];return s;}
double score(const double*v,int*o,int*mi){double E[3],D[12];int st[3];if(geo(v,E,D,st))return -1;eval2(E,v[3],v[4],3,st,D,o,0);return fin(3,o,D,v[3],mi);}
double anneal(uint64_t seed,double secs,double*best,const double*init){S=seed*0x9E3779B97F4A7C15ull+88172645463325252ull;for(int i=0;i<9;i++)rnd();
 double v[NV],w[NV],cur=-1,bs=-1;int o[20],mi;clock_t t0=clock();double sg[NV]={.03,.1,6,.06,.05,12,12,12,.6,.6,.6};
 if(init){memcpy(v,init,sizeof v);cur=score(v,o,&mi);}
 while(cur<0||(!init&&cur<200)){if(clock()-t0>secs*CLOCKS_PER_SEC)return -1;
  v[0]=QLO+(QHI-QLO)*rnd();v[1]=LHI*rnd();v[2]=86+28*rnd();double x,z,t;rail(v[0],v[1],&x,&z,&t);v[7]=fmax(20,t-TT3)+rnd()*200;v[6]=v[7]+KM[1]+rnd()*100;v[5]=v[6]+KM[2]+rnd()*80;for(int i=8;i<11;i++)v[i]=6.283*rnd();
  if(v[5]>484||v[6]>431||v[7]>428)continue;int j=3*rnd();double*p=PT[j][(int)v[5+j]];v[3]=atan2(p[0]-x,p[2]-z)+.2*gau();v[4]=atan2(p[1]+110-v[2],hypot(p[0]-x,p[2]-z))+.1*gau();cur=score(v,o,&mi);}
 bs=cur;memcpy(best,v,sizeof v);double t;
 while((t=(double)(clock()-t0)/CLOCKS_PER_SEC/secs)<1){double T=init?15*(1-t)+.5:200*pow(.005,t);for(int k=0;k<50;k++){memcpy(w,v,sizeof v);double sc=pow(10,-1.8*rnd());int m=1+3*rnd();while(m--){int i=NV*rnd();w[i]+=sg[i]*sc*gau();if(i>7&&rnd()<.15)w[i]=6.283*rnd();}
   if(rnd()<.3){double d=12*sc*gau();for(int i=5;i<8;i++)w[i]+=d;}
   if(rnd()<.4){double x0,z0,x1,z1,t_;w[0]=v[0]+.05*sc*gau();w[1]=v[1]+.2*sc*gau();rail(v[0],v[1],&x0,&z0,&t_);rail(w[0],w[1],&x1,&z1,&t_);double cx=0,cz=0;for(int i=0;i<3;i++){int a=v[5+i];cx+=PT[i][a][0]/3;cz+=PT[i][a][2]/3;}w[3]=v[3]+remainder(atan2(cx-x1,cz-z1)-atan2(cx-x0,cz-z0),2*M_PI);}
   if(w[1]<0)w[1]=0;if(w[1]>LHI)w[1]=LHI;
   double s=score(w,o,&mi);if(s<0)continue;if(s>=cur||rnd()<exp((s-cur)/T)){memcpy(v,w,sizeof v);cur=s;if(s>bs){bs=s;memcpy(best,v,sizeof v);}}}}
 return bs;}
