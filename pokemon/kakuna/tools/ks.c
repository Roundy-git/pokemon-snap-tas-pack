#include "emu/rast2.c"
#include <stdio.h>
#define NK 6
static double KX[NK]={1500,-481.07,1233.03,903.194,1468.03,-617.478},KZ[NK]={1133.52,1102.9,841.814,960.968,505.631,-619.419},KY[NK]={-.810056,-4.896,3.766,4.702,-3.40198,3.004},Y0[NK]={1091.13,778.121,908.516,994.859,969.702,936.646},TG[NK]={130.351,15,44.091,5.939,55.243,24.696};
static double R0[2048][3],R1[2048][3],RM[2048]; static int RN;
void setrail(const double*m,const double*a,const double*b,int n){RN=n;for(int i=0;i<n;i++){RM[i]=m[i];for(int k=0;k<3;k++){R0[i][k]=a[3*i+k];R1[i][k]=b[3*i+k];}}}
void eye(double m,double c,double*E){int i=1;while(i<RN-1&&RM[i]<m)i++;double f=(m-RM[i-1])/(RM[i]-RM[i-1]);for(int k=0;k<3;k++){double a=R0[i-1][k]+f*(R0[i][k]-R0[i-1][k]),b=R1[i-1][k]+f*(R1[i][k]-R1[i-1][k]);E[k]=a+c*(b-a);}}
// height T ticks after the trigger, starting s below rest. *ph: 0 fall 1 bounce 2 hang 3 rise 4 done
double height(int i,double s,int T,int*ph){double y=Y0[i]-s,v=0;int t=0;*ph=0;
  while(y>TG[i]){if(t>=T)return y;t++;v+=.66;if(v>50)v=50;y-=v;} *ph=1; double top=y+50; while(y<top){if(t>=T)return y;t++;y+=3.3;} while(y>TG[i]){if(t>=T)return y;t++;y-=3.3;} *ph=2; if(T-t<90)return y; t+=90; *ph=3; while(y<Y0[i]){if(t>=T)return y;t++;y+=9.9;} *ph=4; return y;}
// q: m,c,yaw,pit,T,s0..s5 ; main idx; returns smooth score; o: 5*NK counts ; res[0]=exact
static int NT=1; void setnt(int n){NT=n;}
double score(int mi,const double*q,int*o,double*res){
  double E[3]; eye(q[0],q[1],E); double yaw=q[2],pit=q[3]; int T=(int)(q[4]+.5); double D[NK*4]; int st[NK],ph,id[NK],n=0;
  int mod=80+(T/2)%80;
  double fx=sin(yaw),fz=cos(yaw);
  double r=KY[mi]-atan2(-fx,-fz); while(r>M_PI)r-=2*M_PI; while(r<-M_PI)r+=2*M_PI; r=fabs(r)*180/M_PI; double pose,pen=0; if(r<14.9)pose=1000; else if(r>=90.2&&r<104.8)pose=1000; else {pose=750; double d1=fabs(r-14.9),d2=fmin(fabs(r-90.2),fabs(r-104.8)); pen=4*fmin(d1,d2);} if(r>105)return -1e4;
  for(int i=0;i<NK;i++){ double dx=KX[i]-E[0],dz=KZ[i]-E[2]; if(i!=mi&&dx*fx+dz*fz<0) continue; D[4*n]=KX[i];D[4*n+1]=height(i,q[5+i],T,&ph);D[4*n+2]=KZ[i];D[4*n+3]=KY[i];st[n]=mod;id[n]=i;n++; }
  int w[30]; memset(o,0,5*NK*sizeof(int));
  double cy=cos(yaw),sy=sin(yaw),cp=cos(pit),sp=sin(pit),R[NK][2]; double F[11]={-cy,0,sy,-sp*sy,cp,-sp*cy,cp*sy,sp,cp*cy,0,0};
  static float zt[W*H],zp[NK][W*H],zw[W*H]; double t15=tan(M_PI/12),t30=tan(M_PI/6); memset(w,0,sizeof w);
  for(int i=0;i<n;i++){R[i][0]=cos(D[4*i+3]);R[i][1]=sin(D[4*i+3]);}
  int a=0; for(int i=0;i<n;i++) if(id[i]==mi)a=i;
  F[9]=F[10]=24/t15; for(int k=0;k<W*H;k++)zp[a][k]=9; draw(MT[st[a]],MS[st[a]],0,R[a],D+4*a,E,F,zp[a]); int px=0,ce=0; for(int k=0;k<W*H;k++)if(zp[a][k]<8){px++;int x=k%W,y=k/W;if(x>=30&&x<=33&&y>=22&&y<=25)ce++;}
  if(res)res[0]=0; if(!ce||px<250) return px-5000+(ce?500:0);
  F[9]=F[10]=24/t15; for(int i=0;i<n;i++){ int any=i==a; if(i!=a){for(int k=0;k<W*H;k++)zp[i][k]=9; draw(MT[st[i]],MS[st[i]],0,R[i],D+4*i,E,F,zp[i]); for(int k=0;k<W*H;k++)if(zp[i][k]<8){any=1;break;}}
    if(any){ F[9]=F[10]=24/t30; for(int k=0;k<W*H;k++)zw[k]=9; draw(MT[st[i]],MS[st[i]],0,R[i],D+4*i,E,F,zw); F[9]=F[10]=24/t15; for(int k=0;k<W*H;k++) if(zw[k]<8){int x=k%W,y=k/W; w[5*i]++; if(x>=17&&x<=46&&y>=13&&y<=34)w[5*i+1]++;} } }
  for(int k=0;k<W*H;k++)zt[k]=9; draw(TT,TN,TC,0,0,E,F,zt);
  for(int k=0;k<W*H;k++){int b=-1;float z=zt[k];for(int i=0;i<n;i++){if(zp[i][k]<8)w[5*i+2]++;if(zp[i][k]<z){z=zp[i][k];b=i;}} if(b>=0)w[5*b+3]++;}
  w[5*a+4]=ce; double S=0,X=0,vm=0; 
  for(int i=0;i<n;i++){ int tot=w[5*i+1]?w[5*i]*w[5*i+2]/w[5*i+1]:w[5*i]*4,cl=w[5*i+3]; for(int k=0;k<5;k++)o[5*id[i]+k]=w[5*i+k]; if(cl<4||!tot)continue; double f=.2+.8*(fmin(cl,768)-4)/764,v=fmin(1,(double)cl/tot),z=f*v*1000,xz=10*floor((10*floor((f*1000+5)/10)*v+5)/10); if(i==a){S+=2*z;X+=2*xz;vm=v;}else{S+=z;X+=xz;} }
  if(vm<.6)return S-3000; if(res)res[0]=X+2*pose; return S+2*pose-pen; }
static unsigned long long sd; static double U(){sd^=sd<<13;sd^=sd>>7;sd^=sd<<17;return (sd>>11)/9007199254740992.;} static double G(){return sqrt(-2*log(U()+1e-300))*cos(2*M_PI*U());}
#include <time.h>
// mode bits: 1 hang only(all in phase 2) 2 free start offsets
static double DL=0; void setdl(double d){DL=d;}
double climb(int mi,double*q,int it,int mode,double Tlo,double Thi,double mlo,double mhi){
  static const double sg[5]={.004,.05,.03,.03,4}; double b[11],c[11]; int o[30]; memcpy(b,q,88); double B=score(mi,b,o,0),C=B; memcpy(c,b,88);
  for(int n=0;n<it;n++){ double z[11]; memcpy(z,c,88); double k=pow(10,-1.8*U())*1.5; int any=0;
    for(int i=0;i<5;i++) if(U()<.4){ if(i==4&&Thi<=Tlo)continue; z[i]+=sg[i]*k*G();any=1;}
    if(mode&2) for(int i=0;i<NK;i++) if(U()<.25) z[5+i]=U()<.2?(U()<.5?0:400*U()):fmin(400,fmax(0,z[5+i]+60*k*G()));
    z[0]=fmin(mhi,fmax(mlo,z[0])); z[1]=fmin(1,fmax(0,z[1])); z[4]=fmin(Thi,fmax(Tlo,z[4])); z[3]=fmin(1.2,fmax(-1.0,z[3]));
    double s=score(mi,z,o,0),tp=25.*(1-(double)n/it); if(s>C||U()<exp((s-C)/(tp+.01))){C=s;memcpy(c,z,88);if(s>B){B=s;memcpy(b,z,88);}} }
  memcpy(q,b,88); return B; }
int search(int mi,unsigned long long seed,double secs,int mode,double Tlo,double Thi,double mlo,double mhi,int it,double*out,int cap){ // out: 12 per result
  sd=seed*7919+12345; for(int i=0;i<20;i++)U(); struct timespec t0,t; clock_gettime(CLOCK_MONOTONIC,&t0); int n=0;
  while(n<cap){ clock_gettime(CLOCK_MONOTONIC,&t); if(t.tv_sec-t0.tv_sec>secs)break; double q[11],bq[11],b=-1e9; int o[30],ph;
    for(int k=0;k<300;k++){ q[0]=mlo+(mhi-mlo)*U(); q[1]=U(); q[4]=Tlo+(Thi-Tlo)*U(); for(int i=0;i<NK;i++)q[5+i]=(mode&2)?(U()<.4?0:400*U()):0; double E[3]; eye(q[0],q[1],E); double dx=KX[mi]-E[0],dz=KZ[mi]-E[2],h=height(mi,q[5+mi],(int)(q[4]+.5),&ph)+70-E[1],d=hypot(dx,dz); if(hypot(d,h)>420||hypot(d,h)<90)continue; q[2]=atan2(dx,dz)+.12*G(); q[3]=atan2(h,d)+.06*G(); double s=score(mi,q,o,0); if(s>b){b=s;memcpy(bq,q,88);} }
    if(b<2500)continue; b=climb(mi,bq,it,mode,Tlo,Thi,mlo,mhi); memcpy(out+12*n,bq,88); double r[1]; score(mi,bq,o,r); out[12*n+11]=r[0]; n++; }
  return n; }
// silhouettes for checking: mon i alone, normal view
void dbg(int i,const double*q,int wide,float*z){ double E[3]; eye(q[0],q[1],E); double yaw=q[2],pit=q[3]; int T=(int)(q[4]+.5),ph; double D[3]={KX[i],height(i,q[5+i],T,&ph),KZ[i]},R[2]={cos(KY[i]),sin(KY[i])}; double cy=cos(yaw),sy=sin(yaw),cp=cos(pit),sp=sin(pit); double F[11]={-cy,0,sy,-sp*sy,cp,-sp*cy,cp*sy,sp,cp*cy,0,0}; F[9]=F[10]=24/tan(wide?M_PI/6:M_PI/12); for(int k=0;k<W*H;k++)z[k]=9; int mod=80+(T/2)%80; draw(MT[mod],MS[mod],0,R,D,E,F,z);}
