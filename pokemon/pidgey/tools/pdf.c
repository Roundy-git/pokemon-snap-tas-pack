#include "emu/rast3.c"
#include <stdio.h>
#include <time.h>
#define NT 4000
typedef struct{double x,y,z,yaw;int st,an;}R_;
static R_ TB[3][NT]; static int TV[3];
void setrow(int k,int t,double x,double y,double z,double yaw,int st,int an){TB[k][t]=(R_){x,y,z,yaw,st,an}; if(t+1>TV[k])TV[k]=t+1;}
static double CX=150,CY=220,DMIN1=12,DMIN2=9,DYM=0,VMIN=0.25,ZLO=-1500,ZHI=-600; void setcam(double x,double y){CX=x;CY=y;} void setcon(double a,double b,double c,double v,double zl,double zh){DMIN1=a;DMIN2=b;DYM=c;VMIN=v;ZLO=zl;ZHI=zh;}
static unsigned long long sd; static double U(){sd^=sd<<13;sd^=sd>>7;sd^=sd<<17;return (sd>>11)/9007199254740992.;} static double G(){return sqrt(-2*log(U()+1e-300))*cos(2*M_PI*U());}
// q: camz,yaw,pit, t_a,t_c,t_e, dy_a,dy_c,dy_e. returns smooth, res exact, o counts 15
static int NOTER=0; static int FLY=0; static double RL[9],RH[9]; static int RG=0; void setrg(const double*a,const double*b){RG=1;memcpy(RL,a,72);memcpy(RH,b,72);} void setfly(int n){FLY=n;}
double score(const double*q,int mi,int*o,double*res){
  double E[3]={CX,CY,q[0]},D[12]; int st[3],an[3];
  for(int i=0;i<3;i++){int t=(int)(q[3+i]+.5); if(t<0)t=0; if(t>=TV[i])t=TV[i]-1; R_*r=&TB[i][t]; D[4*i]=r->x;D[4*i+1]=r->y+q[6+i];D[4*i+2]=r->z;D[4*i+3]=r->yaw;st[i]=r->st;an[i]=r->an;}
  if(res)*res=0; if(an[mi]!=2) return -9000;
  int tn=TN; if(NOTER)TN=0; eval2(E,q[1],q[2],3,st,D,o,0); TN=tn;
  // columns: wide,cenw,px,clr,ctr
  double S=0,vm=0; int best=-1; double X=0; double z[3],xz[3],v[3];
  for(int i=0;i<3;i++){int*w=o+5*i; int tot=w[1]?w[0]*w[2]/w[1]:w[0]*4,cl=w[3]; z[i]=xz[i]=v[i]=0; if(cl<4||!tot)continue; double f=.2+.8*(fmin(cl,768)-4)/764; v[i]=fmin(1,(double)cl/tot); z[i]=f*v[i]*1000; xz[i]=10*floor((10*floor((f*1000+5)/10)*v[i]+5)/10); if(w[4]&&v[i]>=.65&&(best<0||cl>o[5*best+3]))best=i; }
  int*w=o+5*mi; if(!w[4]) return -5000+w[2];
  S=2*z[mi]; double pen=0; for(int i=0;i<3;i++) if(i!=mi){S+=z[i]; if(o[5*i+4]&&o[5*i+3]>=o[5*mi+3]&&v[i]>=.65)pen+=50+o[5*i+3]-o[5*mi+3];}
  if(v[mi]<.65) return S-3000; if(best==mi&&res){*res=2500+2*xz[mi];for(int i=0;i<3;i++)if(i!=mi)*res+=xz[i];}
  return S+2500-pen;}
static int FZ=0; void setfz(int n){FZ=n;}
static int ONE=0; void setone(int n){ONE=n;} static double AL=0,AH=0; void setal(double a,double b){AL=a;AH=b;}
static int fix(double*q){ if(ONE){q[6]=q[7]=0;} if(AH>0){double d=q[4]-q[3];if(d<AL)q[3]=q[4]-AL;if(d>AH)q[3]=q[4]-AH;} if(q[4]<q[3]+DMIN2)q[4]=q[3]+DMIN2; if(q[5]<q[4]+DMIN1)q[5]=q[4]+DMIN1; for(int i=0;i<3;i++){ if(q[3+i]<0||q[3+i]>=TV[i]-1)return 0; q[6+i]=fmin(0,fmax(-DYM,q[6+i])); } q[0]=fmin(ZHI,fmax(ZLO,q[0])); return (q[0]+2373)>VMIN*q[3]&&(q[0]+2373)<10*q[3]; }
double climb(double*q,int mi,int it){ static const double sg[9]={25,.05,.05,12,12,12,8,8,8}; double c[9],b[9];int o[15]; memcpy(b,q,72);memcpy(c,q,72); double B=score(q,mi,o,0),C=B;
  for(int n=0;n<it;n++){ double z[9]; memcpy(z,c,72); double k=pow(10,-1.8*U())*1.6; if(FZ){z[1]+=.05*k*G();z[2]+=.05*k*G();if(U()<.4)z[8]=fmin(0,fmax(-DYM,z[8]+8*k*G()));} else for(int i=0;i<9;i++)if(U()<.4&&(i<6||DYM>0))z[i]+=sg[i]*k*G(); if(!FZ&&U()<.3){double d=sg[3]*k*G();for(int i=3;i<6;i++)z[i]+=d;} if(!FZ&&!fix(z))continue; double tp=30.*(1-(double)n/it),th=C+(tp+.01)*log(U()+1e-300); NOTER=1; double s=score(z,mi,o,0); NOTER=0; if(s>=th&&(s=score(z,mi,o,0))>=th){C=s;memcpy(c,z,72);if(s>B){B=s;memcpy(b,z,72);}} }
  memcpy(q,b,72); return B;}
int search(unsigned long long seed,double secs,int mi,int it,double*out,int cap){ sd=seed*7919+12345;for(int i=0;i<20;i++)U(); struct timespec a,t;clock_gettime(CLOCK_MONOTONIC,&a);int n=0,o[15];
  while(n<cap){clock_gettime(CLOCK_MONOTONIC,&t);if(t.tv_sec-a.tv_sec>secs)break; double b=-1e9,bq[9];
   for(int k=0;k<400;k++){ double q[9]={0}; q[0]=ZLO+(ZHI-ZLO)*U(); int lo=-1,hi=0; for(int j=0;j<TV[mi];j++)if(TB[mi][j].an==2){if(lo<0)lo=j;hi=j;} q[3+mi]=lo+(hi-lo)*U(); 
     for(int j=mi-1;j>=0;j--)q[3+j]=q[4+j]-9-300*U()*U(); for(int j=mi+1;j<3;j++)q[3+j]=(FLY&&j==2)?1200+U()*(TV[2]-1201):q[2+j]+12+300*U()*U(); for(int i=0;i<3;i++)q[6+i]=-DYM*U(); if(RG){for(int i=0;i<9;i++)if(i!=1&&i!=2)q[i]=RL[i]+(RH[i]-RL[i])*U();} if(!fix(q))continue; R_*r=&TB[mi][(int)(q[3+mi]+.5)]; if(r->an!=2)continue; double dx=r->x-CX,dz=r->z-q[0],h=r->y+q[6+mi]+20-CY,d=hypot(dx,dz); if(hypot(d,h)>260||hypot(d,h)<60)continue; q[1]=atan2(dx,dz)+.15*G();q[2]=atan2(h,d)+.12*G(); NOTER=1;double s=score(q,mi,o,0);NOTER=0;if(s>b){b=s;memcpy(bq,q,72);} }
   if(b<2500)continue; b=climb(bq,mi,it/5); if(n>8){double w=0;for(int j=0;j<n;j++)w=fmax(w,out[11*j+10]); if(b<w-250)continue;} climb(bq,mi,it); memcpy(out+11*n,bq,72); double r[1]; out[11*n+10]=score(bq,mi,o,r); out[11*n+9]=r[0]; n++; } return n;}

void seed(unsigned long long k){sd=k*7919+12345;for(int i=0;i<20;i++)U();}
