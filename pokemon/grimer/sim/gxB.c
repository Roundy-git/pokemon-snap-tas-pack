#include "rast3.c"
#include <time.h>
#include <stdio.h>
static double RP[4096][3];static int RN;void setrail(const double*a,int n){RN=n;memcpy(RP,a,24*n);}
static float*GX[4],*GZ[4];static int GN[4];static double GY[4];static unsigned char*MK[4];static int GW,GH;static double X0,Z0,GS;
void setgrid(int w,int h,double x0,double z0,double s){GW=w;GH=h;X0=x0;Z0=z0;GS=s;}
void setreg(int i,const float*x,const float*z,int n,double y,const unsigned char*m){GX[i]=(float*)x;GZ[i]=(float*)z;GN[i]=n;GY[i]=y;MK[i]=(unsigned char*)m;}
static int in(int i,double x,double z){int a=lround((x-X0)/GS),b=lround((z-Z0)/GS);return a>=0&&b>=0&&a<GW&&b<GH&&MK[i][b*GW+a];}
// state: 0 rail,1 lat,2 dy,3 yaw,4 pit, then per mon x,z,yaw,model(-1 none)
#define NV 21
static double LAT=150,BOB=15;void setlim(double a,double b){LAT=a;BOB=b;}
static double W1=1;
void eye(const double*q,double*E){double r=q[0];if(r<0)r=0;if(r>RN-1.001)r=RN-1.001;int i=(int)r;double f=r-i;int a=i>3?i-3:0,b=i+4<RN?i+4:RN-1;double tx=RP[b][0]-RP[a][0],tz=RP[b][2]-RP[a][2],l=hypot(tx,tz)+1e-9;for(int k=0;k<3;k++)E[k]=RP[i][k]+f*(RP[i+1][k]-RP[i][k]);E[0]+=q[1]*tz/l;E[2]-=q[1]*tx/l;E[1]+=q[2];}
static int NM=4;void setnm(int n){NM=n;}
double score(int a,const double*q,int*w,double*ex,const double*Eo){double E[3];if(Eo)memcpy(E,Eo,24);else eye(q,E);double yaw=q[3],pit=q[4],cy=cos(yaw),sy=sin(yaw),cp=cos(pit),sp=sin(pit);
 double F[11]={-cy,0,sy,-sp*sy,cp,-sp*cy,cp*sy,sp,cp*cy,0,0},R[4][2],P[4][3];static __thread float zt[W*H],zp[4][W*H],zw[W*H];double t15=tan(M_PI/12),t30=tan(M_PI/6);int st[4];
 memset(w,0,4*5*NM);if(ex)*ex=0;for(int i=0;i<NM;i++){const double*m=q+5+4*i;R[i][0]=cos(m[2]);R[i][1]=sin(m[2]);P[i][0]=m[0];P[i][1]=GY[i];P[i][2]=m[1];st[i]=(int)m[3];for(int k=0;k<W*H;k++)zp[i][k]=9;}
 F[9]=F[10]=24/t15;if(st[a]<0)return -9999;draw(MT[st[a]],MS[st[a]],0,R[a],P[a],E,F,zp[a]);int px=0,ce=0;for(int k=0;k<W*H;k++)if(zp[a][k]<8){px++;int x=k%W,y=k/W;if(x>=30&&x<=33&&y>=22&&y<=25)ce++;}
 if(!ce||px<150)return px-5000+(ce?500:0);
 for(int i=0;i<NM;i++)if(i!=a&&st[i]>=0)draw(MT[st[i]],MS[st[i]],0,R[i],P[i],E,F,zp[i]);
 for(int k=0;k<W*H;k++)zt[k]=9;draw(TT,TN,TC,0,0,E,F,zt);
 for(int k=0;k<W*H;k++){int b=-1;float z=zt[k];for(int i=0;i<NM;i++){if(zp[i][k]<8)w[5*i+2]++;if(zp[i][k]<z){z=zp[i][k];b=i;}}if(b>=0)w[5*b+3]++;}
 w[5*a+4]=ce;F[9]=F[10]=24/t30;for(int i=0;i<NM;i++)if(st[i]>=0&&w[5*i+2]){for(int k=0;k<W*H;k++)zw[k]=9;draw(MT[st[i]],MS[st[i]],0,R[i],P[i],E,F,zw);for(int k=0;k<W*H;k++)if(zw[k]<8){int x=k%W,y=k/W;w[5*i]++;if(x>=17&&x<=46&&y>=13&&y<=34)w[5*i+1]++;}}
 double S=0,X=0,vm=0,f22=q[5+4*a+2]-(yaw+M_PI);while(f22>M_PI)f22-=2*M_PI;while(f22<-M_PI)f22+=2*M_PI;f22=fabs(f22);int an=st[a]/36;static const int pt[12]={1000,750,800,750,750,800,1000,350,200,100,50,10};double ps=an==2?1150:pt[(int)(f22*12/M_PI)>11?11:(int)(f22*12/M_PI)];S=X=2*ps;if(an!=2)S-=f22*3;
 for(int i=0;i<NM;i++){int tot=w[5*i+1]?w[5*i]*w[5*i+2]/w[5*i+1]:w[5*i]*4,cl=w[5*i+3];if(cl<4||tot<=0)continue;double f=.2+.8*(fmin(cl,768)-4)/764,v=fmin(1,(double)cl/tot),z=f*v*1000,xz=10*floor((10*floor((f*1000+5)/10)*v+5)/10);if(i==a){S+=2*z;X+=2*xz;vm=v;}else{S+=z;X+=xz;}}
 if(vm<.6)S-=3000;{int nb=0;for(int i=0;i<NM;i++)if(i!=a&&w[5*i+3]>=4)nb++;if(!nb)S-=6000;}if(ex)*ex=X;return S;}
static __thread unsigned long long sd;static double U(){sd^=sd<<13;sd^=sd>>7;sd^=sd<<17;return (sd>>11)/9007199254740992.;}static double G(){return sqrt(-2*log(U()+1e-300))*cos(2*M_PI*U());}
static unsigned FX=0;void setfix(unsigned f){FX=f;}
// anneal one; q in/out ; lo,hi rail; use bitmask of mons; FX bit i: mon i fixed (pos,yaw,model)
double anneal(int a,double*q,int use,double lo,double hi,int it,unsigned long long seed,int init,double*ex){sd=seed*7919+12345;for(int i=0;i<20;i++)U();int w[20];double b[NV],c[NV],B=-1e9,C;
 if(init){memcpy(b,q,sizeof b);B=score(a,b,w,0,0);}
 else for(int k=0;k<300;k++){double z[NV]={0};z[0]=lo+(hi-lo)*U();z[1]=LAT*(2*U()-1);z[2]=BOB*(2*U()-1);double E[3];eye(z,E);for(int i=0;i<NM;i++){double*m=z+5+4*i;if(!(use>>i&1)){m[3]=-1;continue;}int j=U()*GN[i];m[0]=GX[i][j];m[1]=GZ[i][j];m[2]=2*M_PI*U();m[3]=(int)(180*U());if(FX>>i&1)memcpy(m,q+5+4*i,32);}
   double*m=z+5+4*a,D=hypot(m[0]-E[0],m[1]-E[2]);z[3]=atan2(m[0]-E[0],m[1]-E[2])+.1*G();z[4]=atan2(GY[a]+150+80*G()-E[1],D);if(!(FX>>a&1)&&U()<.8)m[2]=z[3]+M_PI+.1*G();double s=score(a,z,w,0,0);if(s>B){B=s;memcpy(b,z,sizeof b);}}
 memcpy(c,b,sizeof b);C=B;
 for(int n=0;n<it;n++){double z[NV],k=pow(10,-2.2*U());memcpy(z,c,sizeof z);double E[3],E2[3];eye(z,E);
  int r=U()*10;
  if(r<3){if(U()<.7)z[0]=fmin(hi,fmax(lo,z[0]+.2*(hi-lo)*k*G()));if(U()<.5)z[1]=fmin(LAT,fmax(-LAT,z[1]+LAT*k*G()));if(U()<.5)z[2]=fmin(BOB,fmax(-BOB,z[2]+BOB*k*G()));eye(z,E2);double*m=z+5+4*a;double d=atan2(m[0]-E2[0],m[1]-E2[2])-atan2(m[0]-E[0],m[1]-E[2]);z[3]+=d;if(!(FX>>a&1)&&U()<.7)m[2]+=d;}
  if(r==3||r==4||U()<.3){z[3]+=.1*k*G();z[4]+=.1*k*G();}
  if(r>4||U()<.2){int i=U()*NM;if((use>>i&1)&&!(FX>>i&1)){double*m=z+5+4*i;double ox=m[0],oz=m[1];if(U()<.7){m[0]+=400*k*G();m[1]+=400*k*G();if(!in(i,m[0],m[1])){m[0]=ox;m[1]=oz;}}if(U()<.4)m[2]+=2*k*G();if(U()<.4){if(U()<.4)m[3]=(int)((i==a?180:72)*U());else{int A=(int)m[3]/36,t=(int)m[3]%36;t=((t+(int)lround(12*k*G()))%36+36)%36;m[3]=A*36+t;}}
    if(i==a&&U()<.6){double d=atan2(m[0]-E[0],m[1]-E[2])-atan2(ox-E[0],oz-E[2]);z[3]+=d;m[2]+=d;}}}
  double v=score(a,z,w,0,0);double T=30.*(1-(double)n/it)+.05;if(v>C||U()<exp((v-C)/T)){C=v;memcpy(c,z,sizeof z);if(v>B){B=v;memcpy(b,z,sizeof z);}}}
 score(a,b,w,ex,0);memcpy(q,b,sizeof b);return B;}
