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
static double K3[1400][21];static int K3N;void setk3(const double*p,int n){memcpy(K3,p,n*21*8);K3N=n;}static double SL=0,SM=0;void setsm(double a){SM=a;}static double S12[21],S23[21][21],A3[261][21][21];void setk4(const double*a,const double*b,const double*c){memcpy(S12,a,sizeof S12);memcpy(S23,b,sizeof S23);memcpy(A3,c,sizeof A3);}
int feas(double q,double l,double k1,double k2,double k3){double f=(q-4.3)/.0025;if(f<0)f=0;if(f>259.9)f=259.9;int i=f;f-=i;double g=l*20;int j=g;if(j>19)j=19;g-=j;for(int c=20;c>=0;c--){double m=(A3[i][j][c]*(1-f)+A3[i+1][j][c]*f)*(1-g)+(A3[i][j+1][c]*(1-f)+A3[i+1][j+1][c]*f)*g;if(k3<m-SL)continue;for(int b=0;b<21;b++)if(k1-k2>=S12[b]-SM&&k2-k3>=S23[b][c])return 1;}return 0;}
void setsl(double a){SL=a;}
double k3m(double q,double l){double f=(q-4.3)/.0005;if(f<0)return 1e9;if(f>K3N-1.01)f=K3N-1.01;int i=f;f-=i;double g=l*20;int j=g;if(j>19)j=19;g-=j;return (K3[i][j]*(1-f)+K3[i+1][j]*f)*(1-g)+(K3[i][j+1]*(1-f)+K3[i+1][j+1]*f)*g;}
#define NV 11
/* v:0 q,1 lat,2 ey,3 yaw,4 pit,5-7 k1..k3, 8-10 yaw1..3 */
static uint64_t S;static double rnd(){S^=S<<13;S^=S>>7;S^=S<<17;return(S>>11)*(1./9007199254740992.);}
static double gau(){return sqrt(-2*log(rnd()+1e-300))*cos(6.283185307*rnd());}
int geo(const double*v,double*E,double*D,int*st){double t;rail(v[0],v[1],E,E+2,&t);E[1]=v[2];
 if(v[0]<QLO||v[0]>QHI||v[1]<0||v[1]>LHI||v[2]<85.2||v[2]>114.8||v[4]>.785||v[4]<-.39)return 1;
 if(v[5]>484||v[6]>431||v[7]>428)return 2;
 for(int i=0;i<3;i++){double k=v[5+i];int a=k;double f=k-a;for(int j=0;j<3;j++)D[4*i+j]=PT[i][a][j]*(1-f)+PT[i][a+1][j]*f;D[4*i+3]=(YM>>i&1)?k*M_PI/60:v[8+i];
  double at=fmod(.8*k,59.);st[i]=(int)(at*2+.5);
  if(hypot(D[4*i]-E[0],D[4*i+2]-E[2])<D0&&fabs(D[4*i+1]-E[1])<200)return 3;}
 return 0;}
static int pose(double yaw,double cy){double f=yaw-cy-M_PI;f=fabs(remainder(f,2*M_PI));double g=f*180/M_PI;int b=g/15;if((g>14.2&&g<15)||(g>89.9&&g<90.8)||(g>104.2&&g<105))return 700;static int T[12]={1000,750,800,750,750,800,1000,350,200,100,50,10};return T[b>11?11:b];}
static int CM=3;void setcm(int c){CM=c;}
double fin(int n,const int*o,const double*D,double cy,int*mi){double f[4],pt[4];int c=-1,bc=-1;for(int i=0;i<n;i++){const int*q=o+5*i;double tot=q[1]?(double)(q[0]*q[2]/q[1]):q[0]*4.;int cl=q[3]-(q[3]>400?8:q[3]>100?4:0);f[i]=cl>=4?200+800.*((cl>768?768:cl)-4)/764:0;pt[i]=tot>0?fmin(1,q[3]/tot):0;if(q[4]&&pt[i]>=.65&&cl>bc){bc=cl;c=i;}}
 if(c>=0&&o[5*c+4]<CM)c=-1;
 double s=0;*mi=c;if(c<0||pt[c]<.6){for(int i=0;i<n;i++)s+=f[i]*pt[i]*.4;return s;}
 s=2*(f[c]*pt[c]+pose(D[4*c+3],cy));for(int i=0;i<n;i++)if(i!=c)s+=f[i]*pt[i];return s;}
double score(const double*v,int*o,int*mi){double E[3],D[12];int st[3];if(geo(v,E,D,st))return -1;eval2(E,v[3],v[4],3,st,D,o,0);return fin(3,o,D,v[3],mi);}

/* w: 0-4 view, 5 d12, 6 d23, 7 slack3, 8-10 yaw */
static double kmin(double q,double l,double d12,double d23){double f=(q-4.3)/.0025;if(f<0)f=0;if(f>259.9)f=259.9;int i=f;f-=i;if(l<0||l>1)return 1e9;double g=l*20;int j=g;if(j>19)j=19;g-=j;double B=1e9;for(int c=20;c>=0;c--){double m=(A3[i][j][c]*(1-f)+A3[i+1][j][c]*f)*(1-g)+(A3[i][j+1][c]*(1-f)+A3[i+1][j+1][c]*f)*g;if(m>=B)continue;for(int b=0;b<21;b++)if(d12>=S12[b]-SM&&d23>=S23[b][c]){B=m;break;}}return B-SL;}
static int conv(const double*w,double*v){memcpy(v,w,NV*8);if(w[7]<0)return 1;double m=kmin(w[0],w[1],w[5],w[6]);if(m>1e8)return 1;if(m<0)m=0;v[7]=m+w[7]+1e-6;v[6]=v[7]+w[6];v[5]=v[6]+w[5];for(int i=0;i<3;i++)if(YM>>i&1)v[8+i]=v[5+i]*M_PI/60;return 0;}
double anneal(uint64_t seed,double secs,double*best,const double*init){S=seed*0x9E3779B97F4A7C15ull+88172645463325252ull;for(int i=0;i<9;i++)rnd();
 double u[NV],w[NV],v[NV],cur=-1,bs=-1;int o[20],mi;clock_t t0=clock();double sg[NV]={.02,.1,6,.06,.05,8,8,4,.6,.6,.6};
 if(init){memcpy(u,init,sizeof u);u[5]=init[5]-init[6];u[6]=init[6]-init[7];double m=kmin(u[0],u[1],u[5],u[6]);u[7]=fmax(0,init[7]-m);if(!conv(u,v))cur=score(v,o,&mi);}
 while(cur<0||(!init&&cur<200)){if(clock()-t0>secs*CLOCKS_PER_SEC)return -1;
  u[0]=QLO+(QHI-QLO)*rnd();u[1]=LHI*rnd();u[2]=86+28*rnd();u[7]=rnd()<.6?0:40*rnd();u[6]=110+rnd()*90;u[5]=56+rnd()*120;for(int i=8;i<11;i++)u[i]=6.283*rnd();
  if(conv(u,v))continue;if(v[5]>484||v[6]>431||v[7]>428)continue;double x,z,t;rail(v[0],v[1],&x,&z,&t);int j=3*rnd();double*p=PT[j][(int)v[5+j]];u[3]=atan2(p[0]-x,p[2]-z)+.2*gau();u[4]=atan2(p[1]+110-v[2],hypot(p[0]-x,p[2]-z))+.1*gau();conv(u,v);cur=score(v,o,&mi);}
 bs=cur;memcpy(best,v,sizeof v);double t;
 while((t=(double)(clock()-t0)/CLOCKS_PER_SEC/secs)<1){double T=init?25*pow(.04,t):250*pow(.004,t);for(int k=0;k<50;k++){memcpy(w,u,sizeof w);double sc=pow(10,-1.8*rnd());int m=1+3*rnd();while(m--){int i=NV*rnd();w[i]+=sg[i]*sc*gau();if(i>7&&rnd()<.15)w[i]=6.283*rnd();if(i==7&&rnd()<.5)w[7]=0;}
   if(rnd()<.5){w[0]=u[0]+.03*sc*gau();w[1]=u[1]+.2*sc*gau();}
   if(w[1]<0)w[1]=0;if(w[1]>LHI)w[1]=LHI;if(w[7]<0)w[7]=0;double nv[NV];if(conv(w,nv))continue;
   if(rnd()<.7){double cx=0,cz=0,ox=0,oz=0,oy=0,cy=0,x0,z0,x1,z1,t_;if(nv[5]>484||nv[6]>431||nv[7]>428)continue;rail(v[0],v[1],&x0,&z0,&t_);rail(nv[0],nv[1],&x1,&z1,&t_);for(int i=0;i<3;i++){int a=nv[5+i],b=v[5+i];cx+=PT[i][a][0]/3;cz+=PT[i][a][2]/3;cy+=PT[i][a][1]/3;ox+=PT[i][b][0]/3;oz+=PT[i][b][2]/3;oy+=PT[i][b][1]/3;}w[3]+=remainder(atan2(cx-x1,cz-z1)-atan2(ox-x0,oz-z0),2*M_PI);w[4]+=atan2(cy+110-nv[2],hypot(cx-x1,cz-z1))-atan2(oy+110-v[2],hypot(ox-x0,oz-z0));nv[3]=w[3];nv[4]=w[4];}
   double s=score(nv,o,&mi);if(s<0)continue;if(s>=cur||rnd()<exp((s-cur)/T)){memcpy(u,w,sizeof u);memcpy(v,nv,sizeof v);cur=s;if(s>bs){bs=s;memcpy(best,v,sizeof v);}}}}
 return bs;}

/* fixed frame: E, D(xyz,natural yaw), st; optimise yaw,pit and hit ages h in [0,60) for monsters in mask */
double fix(uint64_t seed,int it,const double*E,const double*D0,const int*st,int mask,int gap,double*best){S=seed*0x9E3779B97F4A7C15ull+88172645463325252ull;for(int i=0;i<9;i++)rnd();
 double bs=-1;int o[20],mi;double cx=0,cy=0,cz=0;for(int i=0;i<3;i++){cx+=D0[4*i]/3;cy+=D0[4*i+1]/3;cz+=D0[4*i+2]/3;}double y0=atan2(cx-E[0],cz-E[2]),p0=atan2(cy+110-E[1],hypot(cx-E[0],cz-E[2]));
 for(int rs=0;rs<6;rs++){double u[5]={y0+.12*gau(),p0+.08*gau(),0,0,0},w[5],D[12];for(int i=0;i<3;i++)if(mask>>i&1)u[2+i]=(int)(60*rnd());double cur=-1;
  for(int k=0;k<it;k++){double t=(double)k/it,T=150*pow(.01,t);memcpy(w,u,sizeof w);if(k){double sc=pow(10,-1.8*rnd());if(rnd()<.75){w[0]+=.1*sc*gau();w[1]+=.08*sc*gau();}if(rnd()<.35){int i=3*rnd();if(mask>>i&1)w[2+i]=rnd()<.4?(int)(60*rnd()):w[2+i]+(int)(4*gau());}}
   int bad=w[1]>.785;for(int i=0;i<3;i++){if(w[2+i]<0||w[2+i]>59)bad=1;}
   if(gap)for(int i=0;i<3;i++)for(int j=0;j<i;j++)if((mask>>i&1)&&(mask>>j&1)&&fabs(w[2+i]-w[2+j])<gap)bad=1;
   if(bad)continue;memcpy(D,D0,sizeof D);for(int i=0;i<3;i++)D[4*i+3]+=w[2+i]*M_PI/30;eval2(E,w[0],w[1],3,st,D,o,0);double s=fin(3,o,D,w[0],&mi);
   if(s>=cur||rnd()<exp((s-cur)/T)){cur=s;memcpy(u,w,sizeof u);if(s>bs){bs=s;memcpy(best,w,sizeof w);best[5]=mi;}}}}
 return bs;}
