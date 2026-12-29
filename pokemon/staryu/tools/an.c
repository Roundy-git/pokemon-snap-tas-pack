#include "st.c"
#include "it.c"
#include <time.h>
static uint64_t S_;static double rnd(){S_^=S_<<13;S_^=S_>>7;S_^=S_<<17;return (S_>>11)*(1./9007199254740992.);}
static double gau(){return sqrt(-2*log(rnd()+1e-300))*cos(6.283185307*rnd());}
static double CY[94];static int ST[94];void setcy(const double*c,const int*s){memcpy(CY,c,sizeof CY);memcpy(ST,s,sizeof ST);}
static double P0[2][3],P1[2][3]; /* wrong, true for each line */
void setspot(const double*a,const double*b){memcpy(P0,a,48);memcpy(P1,b,48);}
static double LLO=0,LHI=1;void setlat(double a,double b){LLO=a;LHI=b;}
static int MODE=0;void setmode(int m){MODE=m;} /* 0: orbit pair + approach main ; 1: all free approach (dist>=pre) */
static double SEPA=M_PI/9;void setsep(double s){SEPA=s;}
#define N 18
/* v:0 lat,1 phi,2 which beh main(0..2),3 az main,4 r main,5 bob,6 vyaw,7 vpit, 8..10 yaw, 11..13 t, 14 r2,15 az2, 16 r3, 17 az3 */
static int vis(const double*E,const double*p){double h,n[3];for(int i=1;i<16;i++){double f=i/16.;double x=E[0]+(p[0]-E[0])*f,y=E[1]+(p[1]-E[1])*f,z=E[2]+(p[2]-E[2])*f;gnd(x,z,&h,n);if(h>y)return 0;}return 1;}
double ev(const double*v,double*Eo,double*D,int*st,int*o,int*mi){
  if(v[0]<LLO||v[0]>LHI||v[7]>.785||fabs(v[5])>9.4)return -1;double E[3],Q[3];for(int k=0;k<3;k++){E[k]=P0[0][k]*(1-v[0])+P0[1][k]*v[0];Q[k]=P1[0][k]*(1-v[0])+P1[1][k]*v[0];}E[1]+=100+v[5];
  int mb=(int)v[2];double n[3];
  for(int b=0;b<3;b++){double h,x,z,off=-50;
    double a,r;
    if(b==mb){a=v[3];r=v[4];off=100;}
    else if(MODE==1){int k=(b>mb)?b-1:b;r=v[14+2*k];a=v[15+2*k];off=100;}
    else{a=v[1]+b*SEPA;r=500;}
    x=E[0]+r*sin(a);z=E[2]+r*cos(a);
    if(off>0){if(r>499&&MODE==0)return -1;if(hypot(x-Q[0],z-Q[2])<482)return -1;if(r<120)return -1;}
    gnd(x,z,&h,n);int t=((int)v[11+b]%94+94)%94;st[b]=ST[t];D[4*b]=x;D[4*b+1]=h+off;D[4*b+2]=z;D[4*b+3]=v[8+b];
    double c[3]={x,h+off+CY[t],z};if(!vis(E,c)){D[4*b+1]=-99999;}
  }
  memcpy(Eo,E,24);double yw=v[6];return score(E,yw,v[7],3,st,D,o,mi);}
double run(uint64_t seed,double secs,double*best,double*Eo,double*Do,int*oo,int*mo){S_=seed*0x9E3779B97F4A7C15ull+88172645463325252ull;for(int i=0;i<9;i++)rnd();
  double v[N],w[N],E[3],D[12];int st[3],o[15],mi;double cur=-1,bs=-1;clock_t t0=clock();
  while(cur<900){if((double)(clock()-t0)/CLOCKS_PER_SEC>secs*.5)return -1;v[0]=LLO+(LHI-LLO)*rnd();v[1]=6.2832*rnd();v[2]=floor(3*rnd());v[3]=6.2832*rnd();v[4]=250+249*rnd();v[5]=0;for(int i=8;i<11;i++)v[i]=6.2832*rnd();for(int i=11;i<14;i++)v[i]=94*rnd();v[6]=v[3]+.2*gau();v[8+(int)v[2]]=v[3]+M_PI;v[14]=300+600*rnd();v[16]=300+600*rnd();v[15]=v[3]+.2*gau();v[17]=v[3]+.2*gau();v[7]=.2+.5*rnd();
    if(MODE==0){v[1]=v[3]-SEPA*(rnd()*3-.5);}
    cur=ev(v,E,D,st,o,&mi);}
  bs=cur;memcpy(best,v,sizeof v);double t;while((t=(double)(clock()-t0)/CLOCKS_PER_SEC/secs)<1){double T=80*pow(.02,t);for(int k=0;k<20;k++){memcpy(w,v,sizeof v);double sc=pow(10,-2*rnd());int m=1+(int)(3*rnd());static const double SG[N]={.3,.2,0,.2,80,5,.15,.12,.8,.8,.8,20,20,20,150,.2,150,.2};
    while(m--){int i=(int)(N*rnd());if(i==2){if(rnd()<.1)w[2]=floor(3*rnd());}else{w[i]+=SG[i]*sc*gau();if((i==1||i==3)&&rnd()<.4){double d=w[i]-v[i];w[1]=v[1]+d;w[3]=v[3]+d;w[6]=v[6]+d;for(int q=8;q<11;q++)w[q]=v[q]+d;}}}
    double s=ev(w,E,D,st,o,&mi);if(s<0)continue;if(s>=cur||rnd()<exp((s-cur)/T)){memcpy(v,w,sizeof v);cur=s;if(s>bs){bs=s;memcpy(best,v,sizeof v);}}}}
  ev(best,Eo,Do,st,oo,mo);return bs;}
