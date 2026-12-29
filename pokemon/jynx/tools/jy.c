#include "emu/rast3.c"
#include <time.h>
// mons: 0=J1 1=J2 2=egg. st model index -1 = absent
static double KP[3][4]={{159.238,-1699.494,1396.930,3.20398995},{-85.031,-1699.47,853.413,.52997899},{121.9,-1599.82,1106.8,0}};
void setkp(const double*p){memcpy(KP,p,sizeof KP);}
static double RM[1024],R0[1024][3];static int RN;void setrail(const double*m,const double*a,int n){RN=n;for(int i=0;i<n;i++){RM[i]=m[i];for(int k=0;k<3;k++)R0[i][k]=a[3*i+k];}}
void eye(double m,double*E){int i=1;while(i<RN-1&&RM[i]<m)i++;double f=(m-RM[i-1])/(RM[i]-RM[i-1]);for(int k=0;k<3;k++)E[k]=R0[i-1][k]+f*(R0[i][k]-R0[i-1][k]);}
// q: m,yaw,pit  st[3]; o 15 counts; res exact. returns smooth
double score(int a,const double*q,const int*st,int*w,double*res){double E[3];eye(q[0],E);E[1]+=q[3];double yaw=q[1],pit=q[2],cy=cos(yaw),sy=sin(yaw),cp=cos(pit),sp=sin(pit);
 double F[11]={-cy,0,sy,-sp*sy,cp,-sp*cy,cp*sy,sp,cp*cy,0,0},R[3][2];static float zt[W*H],zp[3][W*H],zw[W*H];double t15=tan(M_PI/12),t30=tan(M_PI/6);
 memset(w,0,60);if(res)*res=0;for(int i=0;i<3;i++){R[i][0]=cos(KP[i][3]);R[i][1]=sin(KP[i][3]);for(int k=0;k<W*H;k++)zp[i][k]=9;}
 F[9]=F[10]=24/t15;draw(MT[st[a]],MS[st[a]],0,R[a],KP[a],E,F,zp[a]);int px=0,ce=0;for(int k=0;k<W*H;k++)if(zp[a][k]<8){px++;int x=k%W,y=k/W;if(x>=30&&x<=33&&y>=22&&y<=25)ce++;}
 if(!ce||px<100)return px-5000+(ce?500:0);
 for(int i=0;i<3;i++)if(i!=a&&st[i]>=0){draw(MT[st[i]],MS[st[i]],0,R[i],KP[i],E,F,zp[i]);}
 for(int k=0;k<W*H;k++)zt[k]=9;draw(TT,TN,TC,0,0,E,F,zt);
 for(int k=0;k<W*H;k++){int b=-1;float z=zt[k];for(int i=0;i<3;i++){if(zp[i][k]<8)w[5*i+2]++;if(zp[i][k]<z){z=zp[i][k];b=i;}}if(b>=0)w[5*b+3]++;}
 w[5*a+4]=ce;F[9]=F[10]=24/t30;for(int i=0;i<2;i++)if(st[i]>=0&&w[5*i+2]){for(int k=0;k<W*H;k++)zw[k]=9;draw(MT[st[i]],MS[st[i]],0,R[i],KP[i],E,F,zw);for(int k=0;k<W*H;k++)if(zw[k]<8){int x=k%W,y=k/W;w[5*i]++;if(x>=17&&x<=46&&y>=13&&y<=34)w[5*i+1]++;}}
 double S=2400,X=2400,vm=0;for(int i=0;i<2;i++){int tot=w[5*i+1]?w[5*i]*w[5*i+2]/w[5*i+1]:w[5*i]*4,cl=w[5*i+3];if(cl<4||tot<=0)continue;double f=.2+.8*(fmin(cl,768)-4)/764,v=fmin(1,(double)cl/tot),z=f*v*1000,xz=10*floor((10*floor((f*1000+5)/10)*v+5)/10);if(i==a){S+=2*z;X+=2*xz;vm=v;}else{S+=z;X+=xz;}}
 if(vm<.6)return S-3000;if(res)*res=X;return S;}
static unsigned long long sd;static double U(){sd^=sd<<13;sd^=sd>>7;sd^=sd<<17;return (sd>>11)/9007199254740992.;}static double G(){return sqrt(-2*log(U()+1e-300))*cos(2*M_PI*U());}
// phase models 0..n5-1 ; mode bit1: far phase independent ; egg index or -1 ; out rows: m,yaw,pit,st0,st1,exact,smooth,clrA,clrB
int search(int a,unsigned long long seed,double secs,double mlo,double mhi,int n5,int mode,int egg,int it,double*out,int cap){sd=seed*7919+12345;for(int i=0;i<20;i++)U();struct timespec t0,t;clock_gettime(CLOCK_MONOTONIC,&t0);int n=0,w[15];
 while(n<cap){clock_gettime(CLOCK_MONOTONIC,&t);if(t.tv_sec-t0.tv_sec>secs)break;double b[4],B=-1e9,q[4];int s[3]={0,0,egg},bs[3];
  for(int k=0;k<100;k++){q[0]=mlo+(mhi-mlo)*U();q[3]=80*U()-40;double E[3];eye(q[0],E);E[1]+=q[3];double dx=KP[a][0]-E[0],dz=KP[a][2]-E[2],D=hypot(dx,dz);{double dy=atan2(KP[1-a][0]-E[0],KP[1-a][2]-E[2])-atan2(dx,dz);while(dy>M_PI)dy-=2*M_PI;while(dy<-M_PI)dy+=2*M_PI;q[1]=atan2(dx,dz)+.8*U()*dy+.03*G();}q[2]=atan2(KP[a][1]+90-E[1],D)+.08*G();s[0]=n5*U();s[1]=(mode&1)?(int)(n5*U()):s[0];double z=score(a,q,s,w,0);if(z>B){B=z;memcpy(b,q,32);memcpy(bs,s,12);}}
  double c[4],C=B;int cs[3];memcpy(c,b,32);memcpy(cs,bs,12);
  for(int i=0;i<it;i++){double z[4],k=pow(10,-2*U());memcpy(z,c,32);if(U()<.5)z[3]=fmin(40,fmax(-40,z[3]+20*k*G()));memcpy(s,cs,12);double E[3],E2[3];eye(z[0],E);if(U()<.6)z[0]=fmin(mhi,fmax(mlo,z[0]+.01*k*G()));eye(z[0],E2);if(U()<.5)z[1]+=atan2(KP[a][0]-E2[0],KP[a][2]-E2[2])-atan2(KP[a][0]-E[0],KP[a][2]-E[2]);if(U()<.6)z[1]+=.06*k*G();if(U()<.6)z[2]+=.06*k*G();
   if(U()<.3){int d=round(6*G()*k*3);s[a]=((s[a]+d)%n5+n5)%n5;if(!(mode&1))s[1-a]=s[a];}if((mode&1)&&U()<.3){int d=round(20*G());s[1-a]=((s[1-a]+d)%n5+n5)%n5;}
   double v=score(a,z,s,w,0);if(v>C||U()<exp((v-C)/(15.*(1-(double)i/it)+.01))){C=v;memcpy(c,z,32);memcpy(cs,s,12);if(v>B){B=v;memcpy(b,z,32);memcpy(bs,s,12);}}}
  double r;score(a,b,bs,w,&r);double*o=out+10*n++;memcpy(o,b,24);o[9]=b[3];o[3]=bs[0];o[4]=bs[1];o[5]=r;o[6]=B;o[7]=w[5*a+3];o[8]=w[5*(1-a)+3];}
 return n;}

double land(int a,double p,double bob,int s0,int s1,double*yp,int it,unsigned long long seed){sd=seed*7919+12345;for(int i=0;i<20;i++)U();int st[3]={s0,s1,-1},w[15];double b[4]={p,yp[0],yp[1],bob},c[4],B=score(a,b,st,w,0),C=B;memcpy(c,b,32);
 for(int i=0;i<it;i++){double z[4],k=pow(10,-2*U());memcpy(z,c,32);z[1]+=.04*k*G();z[2]+=.03*k*G();double v=score(a,z,st,w,0);if(v>C||U()<exp((v-C)/(8.*(1-(double)i/it)+.01))){C=v;memcpy(c,z,32);if(v>B){B=v;memcpy(b,z,32);}}}
 yp[0]=b[1];yp[1]=b[2];return B;}
