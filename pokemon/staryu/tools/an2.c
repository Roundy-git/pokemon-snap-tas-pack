#include "st.c"
#include "it.c"
#include <time.h>
static uint64_t S_;static double rnd(){S_^=S_<<13;S_^=S_>>7;S_^=S_<<17;return (S_>>11)*(1./9007199254740992.);}
static double gau(){return sqrt(-2*log(rnd()+1e-300))*cos(6.283185307*rnd());}
static double CY[94];static int ST[94];void setcy(const double*c,const int*s){memcpy(CY,c,sizeof CY);memcpy(ST,s,sizeof ST);}
static double P0[2][3],P1[2][3]; /* wrong, true for each line */
void setspot(const double*a,const double*b){memcpy(P0,a,48);memcpy(P1,b,48);}
static double TL_[3]={0,0,0},TH_[3]={94,94,94};void settw(const double*a,const double*b){memcpy(TL_,a,24);memcpy(TH_,b,24);}static double PH0=-1,PHW=9;void setph(double a,double w){PH0=a;PHW=w;}static double LLO=0,LHI=1;void setlat(double a,double b){LLO=a;LHI=b;}
static int MODE=0;void setmode(int m){MODE=m;} /* 0: orbit pair + approach main ; 1: all free approach (dist>=pre) */
static double KS=0;void setks(double k){KS=k;}static double SEPA=M_PI/9;void setsep(double s){SEPA=s;}
static int KKD[3];static double AL[3],AH[3];void setkind(const int*k,const double*l,const double*h){memcpy(KKD,k,12);memcpy(AL,l,24);memcpy(AH,h,24);}
#define N 20
/* v:0 lat,1 phi,2 which beh main(0..2),3 az main,4 r main,5 bob,6 vyaw,7 vpit, 8..10 yaw, 11..13 t, 14 r2,15 az2, 16 r3, 17 az3 */
static int vis(const double*E,const double*p){double h,n[3];for(int i=1;i<16;i++){double f=i/16.;double x=E[0]+(p[0]-E[0])*f,y=E[1]+(p[1]-E[1])*f,z=E[2]+(p[2]-E[2])*f;gnd(x,z,&h,n);if(h>y)return 0;}return 1;}
double ev(const double*v,double*Eo,double*D,int*st,int*o,int*mi){
  if(fabs(remainder(v[1]-PH0,2*M_PI))>PHW)return -1;if(v[0]<LLO||v[0]>LHI||v[7]>.785||fabs(v[5])>9.4)return -1;double E[3],Q[3];for(int k=0;k<3;k++){E[k]=P0[0][k]*(1-v[0])+P0[1][k]*v[0];Q[k]=P1[0][k]*(1-v[0])+P1[1][k]*v[0];}E[1]+=100+v[5];
  int mb=(int)v[2];double n[3];
  for(int b=0;b<3;b++){double h,x,z,off=-50;
    double a,r;
    if(KKD[b]==2){a=v[14+b];r=500;off=100;x=E[0]+r*sin(a);z=E[2]+r*cos(a);}
    else if(KKD[b]){a=v[14+b];r=v[17+b];if(a-KS*(r-600)<AL[b]||a-KS*(r-600)>AH[b]||r<490||r>900)return -1;x=Q[0]+r*sin(a);z=Q[2]+r*cos(a);off=100;if(hypot(x-E[0],z-E[2])<150)return -1;}
    else{a=v[1]+b*SEPA;r=500;x=E[0]+r*sin(a);z=E[2]+r*cos(a);}
    if(KKD[b]==1)((double*)v)[8+b]=atan2(Q[0]-x,Q[2]-z);gnd(x,z,&h,n);int t=((int)v[11+b]%94+94)%94;if(t<TL_[b]||t>TH_[b])return -1;st[b]=ST[t];D[4*b]=x;D[4*b+1]=h+off;D[4*b+2]=z;D[4*b+3]=v[8+b];
    double c[3]={x,h+off+CY[t],z};if(!vis(E,c)){D[4*b+1]=-99999;}
  }
  memcpy(Eo,E,24);double yw=v[6];return score(E,yw,v[7],3,st,D,o,mi);}
double run(uint64_t seed,double secs,double*best,double*Eo,double*Do,int*oo,int*mo){S_=seed*0x9E3779B97F4A7C15ull+88172645463325252ull;for(int i=0;i<9;i++)rnd();
  double v[N],w[N],E[3],D[12];int st[3],o[15],mi;double cur=-1,bs=-1;clock_t t0=clock();
  while(cur<600){if((double)(clock()-t0)/CLOCKS_PER_SEC>secs*.5)return -1;v[0]=LLO+(LHI-LLO)*rnd();v[1]=6.2832*rnd();v[2]=v[3]=v[4]=v[5]=0;for(int i=8;i<11;i++)v[i]=6.2832*rnd();for(int i=11;i<14;i++)v[i]=94*rnd();for(int b=0;b<3;b++){v[14+b]=KKD[b]==2?6.2832*rnd():AL[b]+(AH[b]-AL[b])*rnd();v[17+b]=490+410*rnd();}v[6]=6.2832*rnd();v[7]=.1+.6*rnd();cur=ev(v,E,D,st,o,&mi);}
  bs=cur;memcpy(best,v,sizeof v);double t;while((t=(double)(clock()-t0)/CLOCKS_PER_SEC/secs)<1){double T=80*pow(.02,t);for(int k=0;k<20;k++){memcpy(w,v,sizeof v);double sc=pow(10,-2*rnd());int m=1+(int)(3*rnd());static const double SG[N]={.3,.2,0,0,0,5,.15,.12,.8,.8,.8,20,20,20,.15,.15,.15,60,60,60};
    while(m--){int i=(int)(N*rnd());{w[i]+=SG[i]*sc*gau();if(i==1&&rnd()<.4){double d=w[i]-v[i];w[6]=v[6]+d;for(int q=8;q<11;q++)if(!KKD[q-8])w[q]=v[q]+d;}}}
    double s=ev(w,E,D,st,o,&mi);if(s<0)continue;if(s>=cur||rnd()<exp((s-cur)/T)){memcpy(v,w,sizeof v);cur=s;if(s>bs){bs=s;memcpy(best,v,sizeof v);}}}}
  ev(best,Eo,Do,st,oo,mo);return bs;}
