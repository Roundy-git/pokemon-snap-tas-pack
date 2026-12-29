#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static double PT[3][1200][3],OF[3][1200][3]; static unsigned long long S; static double U(){S^=S<<13;S^=S>>7;S^=S<<17;return (S>>11)/9007199254740992.0;} static double G(){return sqrt(-2*log(U()+1e-12))*cos(6.283185*U());}
typedef struct{double q[2+5*3];int d1,d2;} Sol; // z0, speed ; per throw: time(rel a), yaw,pitch
static double run(Sol*s,int tgt,int lo,int hi,int*bt,int pr,double*dd){ double dip[3][1500]; memset(dip,0,sizeof dip); int st[3]={0,-s->d1,-s->d1-s->d2}; // a,c,e start (a ticks)
 double P[5][3],V[5][3]; int on[5]={0}; double best=0; 
 for(int t=300;t<hi;t++){ double cz=s->q[0]+s->q[1]*(t-800);
  double C[3][3]; for(int k=0;k<3;k++){int i=t-st[k]; if(i>1199)i=1199; if(i<0)i=0; for(int j=0;j<3;j++)C[k][j]=PT[k][i][j]+OF[k][i][j]; C[k][1]+=dip[k][t];}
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
int main(int c,char**a){ const char*n="ace"; for(int k=0;k<3;k++){char f[64];sprintf(f,"path_%c.bin",n[k]);FILE*h=fopen(f,"rb");fread(PT[k],8,3600,h);fclose(h);sprintf(f,"off_%c.bin",n[k]);h=fopen(f,"rb");fread(OF[k],8,3600,h);fclose(h);} S=777;
 for(int f=1535;f<1600;f+=20)for(int zz=-1140;zz<=-990;zz+=10)for(int iy=11;iy<26;iy++)for(int ip=4;ip<14;ip++){ double y0=.2+iy*.09,p0=-.1+ip*.09; int g=0,g2=0; double s1=0; for(int k=0;k<60;k++){ Sol s; memset(&s,0,sizeof s);s.q[1]=2.6; s.q[0]=zz+s.q[1]*(1651-f);s.d1=100;s.d2=154; for(int i=0;i<5;i++)s.q[2+3*i]=-1; s.q[2]=f-851+(int)(4*U());s.q[3]=y0+.02*G();s.q[4]=p0+.02*G(); int bt;double v=run(&s,2,600,850,&bt,0,0); g+=v<-60;g2+=v<-100; s1+=v;} if(g>=4)printf("%d %d f%d z %d yaw %.2f pit %.2f mean %.0f\n",g,g2,f,zz,y0,p0,s1/60);} }