#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static double PT[3][1200][3]; static unsigned long long S; static double U(){S^=S<<13;S^=S>>7;S^=S<<17;return (S>>11)/9007199254740992.0;} static double G(){return sqrt(-2*log(U()+1e-12))*cos(6.283185*U());}
typedef struct{double q[2+5*3];int d1,d2;} Sol; // z0, speed ; per throw: time(rel a), yaw,pitch
static double run(Sol*s,int tgt,int lo,int hi,int*bt,int pr,double*dd){ double dip[3][1500]; memset(dip,0,sizeof dip); int st[3]={0,-s->d1,-s->d1-s->d2}; // a,c,e start (a ticks)
 double P[5][3],V[5][3]; int on[5]={0}; double best=0; 
 for(int t=300;t<hi;t++){ double cz=s->q[0]+s->q[1]*(t-800);
  double C[3][3]; for(int k=0;k<3;k++){int i=t-st[k]; if(i>1199)i=1199; if(i<0)i=0; for(int j=0;j<3;j++)C[k][j]=PT[k][i][j]; C[k][1]+=37+dip[k][t];}
  for(int n=0;n<5;n++){ int tt=(int)s->q[2+3*n]; if(t==tt){ double y=s->q[3+3*n],p=s->q[4+3*n]; P[n][0]=150;P[n][1]=222;P[n][2]=cz; V[n][0]=50*cos(p)*sin(y);V[n][1]=50*sin(p);V[n][2]=50*cos(p)*cos(y)+s->q[1]; on[n]=1; continue;}
   if(!on[n])continue; if(P[n][1]<110){on[n]=0;continue;}
   double v[3],sp=0; for(int j=0;j<3;j++){v[j]=V[n][j]*.5;sp+=v[j]*v[j];} sp=sqrt(sp); for(int j=0;j<3;j++)v[j]/=sp; double b=sp;int h=-1;
   for(int k=0;k<3;k++){ double d[3],D=0,f=0; for(int j=0;j<3;j++){d[j]=C[k][j]-P[n][j];D+=d[j]*d[j];f+=d[j]*v[j];} if(f<=0||3600<D-f*f)continue; double x=f-sqrt(3600-(D-f*f)); if(x<b){b=x;h=k;} }
   if(h>=0){ double N[3],m=0,c=0; for(int j=0;j<3;j++){P[n][j]+=b*v[j];N[j]=P[n][j]-C[h][j];m+=N[j]*N[j];} m=sqrt(m); for(int j=0;j<3;j++){N[j]/=m;c+=N[j]*v[j];} double w[3],m2=0; for(int j=0;j<3;j++){w[j]=(v[j]-2*c*N[j])*sp*.5-(j==1?.6:0);m2+=w[j]*w[j];} if(m2<100)for(int j=0;j<3;j++)w[j]=N[j]*10; for(int j=0;j<3;j++){V[n][j]=w[j];P[n][j]+=w[j]*.5;}
     if(pr)printf("t%d hit %c by %d dip %.0f\n",t,"ace"[h],n,dip[h][t]);
     for(int u=1;u<14;u++)if(t+u<1500)dip[h][t+u]-=4.95*(u<=7?u:14-u); }
   else { V[n][1]-=.6; for(int j=0;j<3;j++)P[n][j]+=V[n][j]*.5; } }
  if(t>=lo&&dip[tgt][t]<best){best=dip[tgt][t];*bt=t;if(dd){dd[0]=dip[0][t];dd[1]=dip[1][t];dd[2]=dip[2][t];}} }
 return best;}
int main(int c,char**a){ const char*n="ace"; for(int k=0;k<3;k++){char f[64];sprintf(f,"path_%c.bin",n[k]);FILE*h=fopen(f,"rb");fread(PT[k],8,3600,h);fclose(h);} S=atoi(a[1])*0x9E3779B97F4A7C15ULL+1; int tgt=atoi(a[2]),lo=atoi(a[3]),hi=atoi(a[4]); long N=atol(a[5]); int thr=atoi(a[6]);
 double gb=0; Sol B; for(int rs=0;rs<N;rs++){ Sol s; memset(&s,0,sizeof s); double cur=1;int bt; 
   for(int it=0;it<6000;it++){ Sol x=s; if(it<1500||cur==0){ x.q[0]=-1500+500*U(); x.q[1]=1+2*U(); x.d1=28+(int)(120*U()); x.d2=38+(int)(160*U()); int k0=tgt; double tt=lo-60+U()*(hi-lo+40); for(int i=0;i<5;i++){ x.q[2+3*i]=i<thr?tt-46*(thr-1-i)-(i<thr-1?(int)(10*U()):0):-1; int t=(int)x.q[2+3*i]+18; if(t<0)t=0; int st=k0==0?0:k0==1?-x.d1:-x.d1-x.d2; int ii=t-st; if(ii<0)ii=0;if(ii>1199)ii=1199; double cz=x.q[0]+x.q[1]*(t-818),dx=PT[k0][ii][0]-150+30*G(),dz=PT[k0][ii][2]-cz+30*G(),dy=PT[k0][ii][1]+37-222+30*G(),r=hypot(dx,dz); x.q[3+3*i]=atan2(dx,dz); x.q[4+3*i]=atan2(dy+r*r*.00025,r);} }
     else { double sc=pow(10,-3*U()); if(U()<.3)x.q[0]+=60*sc*G(); if(U()<.2)x.q[1]+=.5*sc*G(); if(x.q[1]<1)x.q[1]=1; if(x.q[1]>3.3)x.q[1]=3.3; if(U()<.2)x.d1+=(int)(10*sc*G()); if(U()<.2)x.d2+=(int)(10*sc*G()); if(x.d1<28)x.d1=28; if(x.d2<38)x.d2=38; int i=(int)(thr*U()); if(U()<.4)x.q[2+3*i]+=(int)(10*G()*sc); x.q[3+3*i]+=.1*sc*G(); x.q[4+3*i]+=.1*sc*G(); int ok=1; for(int k=1;k<thr;k++)if((int)x.q[2+3*k]-(int)x.q[2+3*k-3]<45)ok=0; if(!ok)continue; }
     double v=run(&x,tgt,lo,hi,&bt,0,0); if(v<=cur){cur=v;s=x;} }
   if(cur<gb){gb=cur;B=s;} }
 double dd[3]={0}; int bt; double v=run(&B,tgt,lo,hi,&bt,0,dd); printf("tgt %c thr %d best %.1f at t_a %d dips a %.0f c %.0f e %.0f d1 %d d2 %d z@800 %.0f v %.2f\n",n[tgt],thr,v,bt,dd[0],dd[1],dd[2],B.d1,B.d2,B.q[0],B.q[1]); run(&B,tgt,lo,hi,&bt,1,0); }
