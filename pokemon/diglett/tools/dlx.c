#include "emu/rast3.c"
#include <time.h>
#define NR 1201
static double RL[NR][5][3],M0,M1; void setrail(const double*p,double a,double b){memcpy(RL,p,sizeof RL);M0=a;M1=b;}
void eye(double m,double c,double*E){double u=(m-M0)/(M1-M0)*(NR-1);int i=(int)u;if(i<0)i=0;if(i>NR-2)i=NR-2;u-=i;double v=c*4;int j=(int)v;if(j>3)j=3;v-=j;for(int k=0;k<3;k++)E[k]=(1-u)*((1-v)*RL[i][j][k]+v*RL[i][j+1][k])+u*((1-v)*RL[i+1][j][k]+v*RL[i+1][j+1][k]);}
static double DP[3][4]; void setd(const double*p){memcpy(DP,p,sizeof DP);} static int PO[256]; void setpose(int s,int p){PO[s]=p;}
// d which diglett, st state, q: m c yaw pit ; o wide,cenw,px,clr,ctr ; r exact score
double score(int d,int st,const double*q,int*o,double*r){double E[3];eye(q[0],q[1],E);double yaw=q[2],pit=q[3],cy=cos(yaw),sy=sin(yaw),cp=cos(pit),sp=sin(pit);
 double F[11]={-cy,0,sy,-sp*sy,cp,-sp*cy,cp*sy,sp,cp*cy,0,0},R[2]={cos(DP[d][3]),sin(DP[d][3])}; static float zp[W*H],zt[W*H],zw[W*H]; double t15=tan(M_PI/12),t30=tan(M_PI/6),pen=0,pose=1000;
 if(!PO[st]){double f=DP[d][3]-atan2(-sin(yaw),-cos(yaw));while(f>M_PI)f-=2*M_PI;while(f<-M_PI)f+=2*M_PI;f=fabs(f)*180/M_PI;double e=f<14.95?0:f<=52?f-14.95:f<90.05?90.05-f:f<104.95?0:f-104.95;if(e>0){pose=750;pen=5*e;}}
 memset(o,0,20);if(r)*r=0;F[9]=F[10]=24/t15;for(int k=0;k<W*H;k++)zp[k]=9;draw(MT[st],MS[st],0,R,DP[d],E,F,zp);int px=0,ce=0;for(int k=0;k<W*H;k++)if(zp[k]<8){px++;int x=k%W,y=k/W;if(x>=30&&x<=33&&y>=22&&y<=25)ce++;}
 if(px<150)return px-5000;
 F[9]=F[10]=24/t30;for(int k=0;k<W*H;k++)zw[k]=9;draw(MT[st],MS[st],0,R,DP[d],E,F,zw);for(int k=0;k<W*H;k++)if(zw[k]<8){int x=k%W,y=k/W;o[0]++;if(x>=17&&x<=46&&y>=13&&y<=34)o[1]++;}
 F[9]=F[10]=24/t15;for(int k=0;k<W*H;k++)zt[k]=9;draw(TT,TN,TC,0,0,E,F,zt);int cl=0;for(int k=0;k<W*H;k++)if(zp[k]<8&&zp[k]<zt[k])cl++;
 o[2]=px;o[3]=cl;o[4]=ce;int tot=o[1]?o[0]*px/o[1]:o[0]*4;if(cl<4||!tot)return -3000;double f=.2+.8*(fmin(cl,768)-4)/764,v=fmin(1,(double)cl/tot);double xz=10*floor((10*floor((f*1000+5)/10)*v+5)/10);
 if(r&&ce&&v>=.65)*r=2*(xz+pose);return 1000*f*v-pen-(ce?0:400);}
static unsigned long long sd=88172645463325252ull;static double U(){sd^=sd<<13;sd^=sd>>7;sd^=sd<<17;return (sd>>11)/9007199254740992.;}static double G(){return sqrt(-2*log(U()+1e-300))*cos(2*M_PI*U());}
int search(int d,int st0,int st1,unsigned long long seed,double secs,double mlo,double mhi,int it,double*out,int cap){sd=seed*7919+12345;for(int i=0;i<20;i++)U();struct timespec t0,t;clock_gettime(CLOCK_MONOTONIC,&t0);int n=0,o[5];
 while(n<cap){clock_gettime(CLOCK_MONOTONIC,&t);if(t.tv_sec-t0.tv_sec>secs)break;double q[4],b[4],B=-1e9;int st=st0+(int)(U()*(st1-st0+1)),bs=st;
  for(int k=0;k<150;k++){q[0]=mlo+(mhi-mlo)*U();q[1]=U();double E[3];eye(q[0],q[1],E);double dx=DP[d][0]-E[0],dz=DP[d][2]-E[2],D=hypot(dx,dz);if(D>700)continue;q[2]=atan2(dx,dz)+.03*G();q[3]=atan2(DP[d][1]+40-E[1],D)+.03*G();double s=score(d,st,q,o,0);if(s>B){B=s;memcpy(b,q,32);}}
  if(B<300)continue;double c[4],C=B;memcpy(c,b,32);
  for(int i=0;i<it;i++){double z[4],k=pow(10,-2*U());memcpy(z,c,32);z[0]+=.02*k*G();z[1]+=.15*k*G();z[2]+=.05*k*G();z[3]+=.05*k*G();if(U()<.5){double E[3],E2[3];eye(c[0],c[1],E);z[0]=fmin(mhi,fmax(mlo,z[0]));z[1]=fmin(1,fmax(0,z[1]));eye(z[0],z[1],E2);z[2]+=atan2(DP[d][0]-E2[0],DP[d][2]-E2[2])-atan2(DP[d][0]-E[0],DP[d][2]-E[2]);}
   z[0]=fmin(mhi,fmax(mlo,z[0]));z[1]=fmin(1,fmax(0,z[1]));int s2=st;if(st1>st0&&U()<.15){s2=st+(U()<.5?-1:1);if(s2<st0||s2>st1)s2=st;}
   double s=score(d,s2,z,o,0);if(s>C||U()<exp((s-C)/(8.*(1-(double)i/it)+.01))){C=s;st=s2;memcpy(c,z,32);if(s>B){B=s;bs=st;memcpy(b,z,32);}}}
  double r;score(d,bs,b,o,&r);double*w=out+8*n++;w[0]=r;w[1]=bs;memcpy(w+2,b,32);w[6]=B;w[7]=o[3];}
 return n;}
double climb(int d,int*pst,double*q,int it,unsigned long long seed,int st0,int st1){sd=seed*7919+12345;for(int i=0;i<20;i++)U();int o[5],st=*pst,bs=st;double c[4],b[4],B=score(d,st,q,o,0),C=B;memcpy(c,q,32);memcpy(b,q,32);
 for(int i=0;i<it;i++){double z[4],k=pow(10,-2.5*U());memcpy(z,c,32);z[0]+=.004*k*G();if(U()<.1)z[1]=fabs(.02*k*G());z[2]+=.03*k*G();z[3]+=.03*k*G();if(U()<.5){double E[3],E2[3];eye(c[0],c[1],E);eye(z[0],z[1],E2);z[2]+=atan2(DP[d][0]-E2[0],DP[d][2]-E2[2])-atan2(DP[d][0]-E[0],DP[d][2]-E[2]);}
  int s2=st;if(U()<.05)s2=st0+(int)(U()*(st1-st0+1));double s=score(d,s2,z,o,0);if(s>C||U()<exp((s-C)/(4.*(1-(double)i/it)+.01))){C=s;st=s2;memcpy(c,z,32);if(s>B){B=s;bs=st;memcpy(b,z,32);}}}
 memcpy(q,b,32);*pst=bs;return B;}
void mask(int d,int st,const double*q,float*zp){double E[3];eye(q[0],q[1],E);double yaw=q[2],pit=q[3],cy=cos(yaw),sy=sin(yaw),cp=cos(pit),sp=sin(pit);double F[11]={-cy,0,sy,-sp*sy,cp,-sp*cy,cp*sy,sp,cp*cy,0,0},R[2]={cos(DP[d][3]),sin(DP[d][3])};F[9]=F[10]=24/tan(M_PI/12);for(int k=0;k<W*H;k++)zp[k]=9;draw(MT[st],MS[st],0,R,DP[d],E,F,zp);}
