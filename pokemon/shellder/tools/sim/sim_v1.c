#include "rast6.c"
#include <stdint.h>
#include <time.h>
/* rail tables: q -> x1 z1 x2 z2 */
static double RL[8192][4];static int NR;static double Q0,DQ;void setrail(const double*r,int n,double a,double d){NR=n;memcpy(RL,r,n*32);Q0=a;DQ=d;}
static void rail(double q,double l,double*x,double*z){double f=(q-Q0)/DQ;if(f<0)f=0;if(f>NR-1.001)f=NR-1.001;int i=f;f-=i;double a[4];for(int k=0;k<4;k++)a[k]=RL[i][k]*(1-f)+RL[i+1][k]*f;*x=a[0]+(a[2]-a[0])*l;*z=a[1]+(a[3]-a[1])*l;}
static double PT[4][520][3];static int PN[4];void setpath(int i,const double*p,int n){memcpy(PT[i],p,n*24);PN[i]=n;}
static double SP[4][3];void setspot(const double*p){memcpy(SP,p,sizeof SP);}
static double TD(double q){double f=(q-Q0)/DQ;if(f<0)f=0;if(f>NR-2)f=NR-2;int i=f;double dx=RL[i+1][0]+RL[i+1][2]-RL[i][0]-RL[i][2],dz=RL[i+1][1]+RL[i+1][3]-RL[i][1]-RL[i][3];return atan2(dx,dz);}
static double B6[4]={4778,0,-3834,0};void set603(const double*p){memcpy(B6,p,32);}
/* v: 0 L0, 1 th1, 2 th2, 3 n1, 4 noff, 5 N, 6 yaw, 7 pit, 8 bobphase, 9 animphase, 10 t603 (0-46: idx1 0..35, idx2 35..46), 11 qstart-lat window, 12-15 spin h (0..60) , 16 when-off start */
#define NV 17
static int U6=1,HM=0;static double LB[NV],UB[NV];void setopt(int u6,int hm,const double*lb,const double*ub){U6=u6;HM=hm;memcpy(LB,lb,sizeof LB);memcpy(UB,ub,sizeof UB);}
static uint64_t S;static double rnd(){S^=S<<13;S^=S>>7;S^=S<<17;return(S>>11)*(1./9007199254740992.);}
static double gau(){return sqrt(-2*log(rnd()+1e-300))*cos(6.283185307*rnd());}
static double ROT=M_PI/90,QS=1.7,QE=2.98;static int G2=0,NP=4;void setg(double r,double a,double b,int g,int n){ROT=r;QS=a;QE=b;G2=g;NP=n;}
/* run cart. returns launches at step count (time since first q=1.6), final q,l */
static int ride(const double*v,double*q_,double*l_,int*kk,int*TT){double q=QS,l=v[0];int n=0;int L[4]={-1,-1,-1,-1};int t0=-1;int off=(int)v[4],N=(int)v[5],n1=(int)v[3],so=(int)v[16];
 for(n=0;n<1200;n++){double x,z;rail(q,l,&x,&z);double y=100+15*sin(2*M_PI*(n)/240.+v[8]);
  for(int i=0;i<NP;i++)if(L[i]<0){double a=x-SP[i][0],b=y-SP[i][1],c=z-SP[i][2];if(a*a+b*b+c*c<1e6){L[i]=n;if(t0<0)t0=n;}}
  if(t0>=0&&n-t0>=N)break;
  double th=t0<0?v[11]:(n-t0<n1?v[1]:v[2]);int dash=!(t0>=0&&n-t0>=so&&n-t0<so+off);
  q+=.0005*(1+.25*cos(th))*(dash?3:1);l+=.005*sin(th);if(l<0)l=0;if(l>1)l=1;
  if(q>QE)return 1;}
 if(t0<0)return 1;*q_=q;*l_=l;*TT=n;for(int i=0;i<4;i++)kk[i]=L[i]<0?-1:n-L[i];return 0;}

int geo(const double*v,double*E,double*D,int*st,int*id,double*q_,double*l_,int*kk){int T;if(ride(v,q_,l_,kk,&T))return -1;rail(*q_,*l_,E,E+2);E[1]=100+15*sin(2*M_PI*T/240.+v[8]);int n=0;
 for(int i=0;i<4;i++){int k=kk[i];if(k<8||k>=PN[i]-6)continue;for(int j=0;j<3;j++)D[4*n+j]=PT[i][k][j];D[4*n+3]=k*ROT+((HM>>i&1)?(int)v[12+i]*M_PI/30:0);st[n]=G2?k%79:((int)(v[9])+T)%79;id[n]=i;n++;}
 if(U6){D[4*n]=B6[0];D[4*n+1]=B6[1];D[4*n+2]=B6[2];D[4*n+3]=B6[3];double t=v[10];st[n]=t<=35?100+(int)(t*2+.5):200+(int)((t-35)*2+.5);if(st[n]>=200&&st[n]>222)st[n]=222;id[n]=4;n++;}
 return n;}
static int pose(double yaw,double cy){double f=yaw-cy-M_PI;f=fabs(remainder(f,2*M_PI));int b=f*180/M_PI/15;static int T[12]={1000,750,800,750,750,800,1000,350,200,100,50,10};return T[b>11?11:b];}
double fin(int n,const int*o,const double*D,const int*id,double cy,int*mi,double*parts){double f[6],pt[6];int c=-1,bc=-1;for(int i=0;i<n;i++){const int*q=o+5*i;double tot=q[1]?(double)(q[0]*q[2]/(double)q[1]):q[0]*4.;int cl=q[3];f[i]=cl>=4?200+800.*((cl>768?768:cl)-4)/764:0;pt[i]=tot>0?fmin(1,q[3]/tot):0;if(q[4]>=2&&pt[i]>=.65&&cl>bc){bc=cl;c=i;}}
 double s=0;*mi=c;if(c<0||f[c]<245){for(int i=0;i<n;i++)s+=f[i]*pt[i]*.5;return s;}
 s=2*(f[c]*pt[c]+(id[c]==4?1200:pose(D[4*c+3],cy)));for(int i=0;i<n;i++)if(i!=c)s+=f[i]*pt[i];if(parts)for(int i=0;i<n;i++)parts[i]=f[i]*pt[i];return s;}
double score(const double*v,int*o,int*mi,double*parts,int*id,int*n_,int*kk,double*ql,double*E,double*D){int st[6];double q,l;int n=geo(v,E,D,st,id,&q,&l,kk);*n_=n;ql[0]=q;ql[1]=l;if(n<1)return -1;for(int i=0;i<n;i++){double d=hypot(D[4*i]-E[0],D[4*i+2]-E[2]);if(d<150&&id[i]<4&&fabs(D[4*i+1]-E[1])<170)return -1;}eval2(E,v[6],v[7],n,st,D,o,0);return fin(n,o,D,id,v[6],mi,parts);}
static double cD[24],cE[3];static int cn,cid[6],cmid;
#define KEEP (memcpy(cD,D,sizeof cD),memcpy(cE,E,24),cn=n,memcpy(cid,id,sizeof cid),cmid=mi>=0?id[mi]:-1)
double anneal(uint64_t seed,double secs,double*best,const double*init){S=seed*0x9E3779B97F4A7C15ull+88172645463325252ull;for(int i=0;i<9;i++)rnd();double v[NV],w[NV],cur=-1,bs=-1,D[24],E[3],ql[2];int o[30],mi,id[6],n,kk[4];clock_t t0=clock();
 static const double sg[NV]={.25,.8,.8,20,20,20,.15,.12,1.,15,5,.6,12,12,12,12,20};
 if(init){memcpy(v,init,sizeof v);cur=score(v,o,&mi,0,id,&n,kk,ql,E,D);}
 while(cur<0||(!init&&cur<250)){if(clock()-t0>secs*CLOCKS_PER_SEC)return -1;for(int i=0;i<NV;i++)v[i]=LB[i]+(UB[i]-LB[i])*rnd();int st[6];double q,l;n=geo(v,E,D,st,id,&q,&l,kk);if(n<2+U6)continue;int j=n*rnd();if(U6&&rnd()<.5)j=n-1;double cx=D[4*j]-E[0],cy=D[4*j+1]+(id[j]==4?(st[j]<200?50+0:250):60)-E[1],cz=D[4*j+2]-E[2];v[6]=atan2(cx,cz)+.25*gau();v[7]=atan2(cy,hypot(cx,cz))+.15*gau();if(v[7]>.785)v[7]=.785;cur=score(v,o,&mi,0,id,&n,kk,ql,E,D);}
 KEEP;bs=cur;memcpy(best,v,sizeof v);double t;int ph=0;setfast(1);while((t=(double)(clock()-t0)/CLOCKS_PER_SEC/secs)<1){double Tm=init?30*pow(.03,t):250*pow(.004,t);if(t>.75&&!ph){ph=1;setfast(0);memcpy(v,best,sizeof v);bs=cur=score(v,o,&mi,0,id,&n,kk,ql,E,D);KEEP;}for(int k=0;k<40;k++){memcpy(w,v,sizeof w);double sc=pow(10,-1.8*rnd());int m=1+3*rnd();while(m--){int i=NV*rnd();w[i]+=sg[i]*sc*gau();if(rnd()<.06)w[i]=LB[i]+(UB[i]-LB[i])*rnd();}
   if(rnd()<.4){w[6]=v[6]+.1*sc*gau();w[7]=v[7]+.08*sc*gau();}int bad=0;for(int i=0;i<NV;i++){if(i==6)continue;if(w[i]<LB[i])w[i]=LB[i];if(w[i]>UB[i])w[i]=UB[i];}
   if(rnd()<.8){double E2[3],D2[24];int st2[6],id2[6],k2[4];double q2,l2;int n2=geo(w,E2,D2,st2,id2,&q2,&l2,k2);if(n2<1)continue;int idm=cmid>=0?cmid:cid[(int)(cn*rnd())];int a=-1,b=-1;for(int i=0;i<cn;i++)if(cid[i]==idm)a=i;for(int i=0;i<n2;i++)if(id2[i]==idm)b=i;if(a>=0&&b>=0){double h=60;w[6]+=remainder(atan2(D2[4*b]-E2[0],D2[4*b+2]-E2[2])-atan2(cD[4*a]-cE[0],cD[4*a+2]-cE[2]),2*M_PI);w[7]+=atan2(D2[4*b+1]+h-E2[1],hypot(D2[4*b]-E2[0],D2[4*b+2]-E2[2]))-atan2(cD[4*a+1]+h-cE[1],hypot(cD[4*a]-cE[0],cD[4*a+2]-cE[2]));if(w[7]>UB[7])w[7]=UB[7];if(w[7]<LB[7])w[7]=LB[7];}}
   double s=score(w,o,&mi,0,id,&n,kk,ql,E,D);if(s<0)continue;if(s>=cur||rnd()<exp((s-cur)/Tm)){memcpy(v,w,sizeof v);cur=s;KEEP;if(s>bs){bs=s;memcpy(best,v,sizeof v);}}}}
 setfast(0);return bs;}
