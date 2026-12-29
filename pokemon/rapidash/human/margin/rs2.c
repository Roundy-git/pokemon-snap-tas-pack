#include "rast3.c"
#define NM 5
#define NV (5+4*NM)
static double RP[4096][3],RL_[4096][3];static int RN;void setrail(const double*a,const double*b,int n){RN=n;memcpy(RP,a,24*n);memcpy(RL_,b,24*n);}
static double PT[3][1024][4];static int PN_[3];void setpath(int i,const double*a,int n){PN_[i]=n;memcpy(PT[i],a,32*n);}
static float*GR;static unsigned char*GB;static int GW,GH;static double X0,Z0,GS;
void setgrid(const float*g,const unsigned char*b,int w,int h,double x0,double z0,double s){GR=(float*)g;GB=(unsigned char*)b;GW=w;GH=h;X0=x0;Z0=z0;GS=s;}
static double gy(double x,double z){double a=(x-X0)/GS,b=(z-Z0)/GS;if(a<0)a=0;if(b<0)b=0;if(a>GW-2)a=GW-2;if(b>GH-2)b=GH-2;int i=a,j=b;double f=a-i,g=b-j;float*q=GR+j*GW+i;return (q[0]*(1-f)+q[1]*f)*(1-g)+(q[GW]*(1-f)+q[GW+1]*f)*g;}
static int ok(double x,double z){int i=lround((x-X0)/GS),j=lround((z-Z0)/GS);return i>=0&&j>=0&&i<GW&&j<GH&&GB[j*GW+i];}
// q: 0 rail 1 lat(-1..1) 2 - 3 yaw 4 pit ; per mon a,b,c,model ; runners 0..2: a=path idx ; free 3,4: x,z,yaw
static int A0[7];void setan(const int*a){memcpy(A0,a,28);}
static int anof(int m){int a=0;while(a<5&&m>=A0[a+1])a++;return a;}
void eye(const double*q,double*E){double r=q[0];if(r<0)r=0;if(r>RN-1.001)r=RN-1.001;int i=r;double f=r-i;for(int k=0;k<3;k++)E[k]=RP[i][k]*(1-f)+RP[i+1][k]*f+q[1]*(RL_[i][k]*(1-f)+RL_[i+1][k]*f);}
static double F2[2]={3427.05,261.99};
static double MIND=0;void setmind(double d){MIND=d;}
void posn(const double*q,int i,double*P){const double*m=q+5+4*i;if(i<3){double r=m[0];if(r<0)r=0;if(r>PN_[i]-1)r=PN_[i]-1;int j=lround(r);memcpy(P,PT[i][j],32);}else{P[0]=m[0];P[2]=m[1];P[1]=gy(m[0],m[1]);P[3]=m[2];}}
static double TP=40;void settp(double a){TP=a;}
static double SHP=0;void setshp(double a){SHP=a;}
static int MINP=150;void setminp(int a){MINP=a;}
static double PXK=.945;void setpx(double a){PXK=a;}
static int CDX=0,CDY=0;void setcd(int a,int b){CDX=a;CDY=b;}
static int CMIN=1,CMAX=10;void setcen(int a,int b){CMIN=a;CMAX=b;}
double score(int a,const double*q,int*w,double*ex){double E[3];eye(q,E);double yaw=q[3],pit=q[4],cy=cos(yaw),sy=sin(yaw),cp=cos(pit),sp=sin(pit);
 double F[11]={-cy,0,sy,-sp*sy,cp,-sp*cy,cp*sy,sp,cp*cy,0,0},R[NM][2],P[NM][4];static __thread float zt[W*H],zp[NM][W*H],zw[W*H];double t15=tan(M_PI/12),t30=tan(M_PI/6);int st[NM];
 memset(w,0,4*5*NM);if(ex)*ex=0;for(int i=0;i<NM;i++){st[i]=(int)q[8+4*i];if(st[i]<0)continue;posn(q,i,P[i]);R[i][0]=cos(P[i][3]);R[i][1]=sin(P[i][3]);for(int k=0;k<W*H;k++)zp[i][k]=9;}
 F[9]=F[10]=24/t15;if(st[a]<0)return -9999;draw(MT[st[a]],MS[st[a]],0,R[a],P[a],E,F,zp[a]);int px=0,ce=0;for(int k=0;k<W*H;k++)if(zp[a][k]<8){px++;int x=k%W,y=k/W;if(x>=30+CDX&&x<=33+CDX&&y>=22+CDY&&y<=25+CDY)ce++;}
 if(!ce||px<MINP)return px-5000+(ce?500:0);
 double pen=0;for(int i=0;i<NM;i++)for(int j=0;j<i;j++)if(st[i]>=0&&st[j]>=0){double d=hypot(P[i][0]-P[j][0],P[i][2]-P[j][2]);if(d<MIND)pen+=5*(MIND-d);}
 for(int i=0;i<NM;i++)if(i!=a&&st[i]>=0)draw(MT[st[i]],MS[st[i]],0,R[i],P[i],E,F,zp[i]);
 for(int k=0;k<W*H;k++)zt[k]=9;draw(TT,TN,TC,0,0,E,F,zt);
 int cv[NM]={0};for(int k=0;k<W*H;k++){int b=-1;float z=zt[k];for(int i=0;i<NM;i++)if(st[i]>=0){if(zp[i][k]<8)w[5*i+2]++;if(zp[i][k]<z){z=zp[i][k];b=i;}}if(b>=0){w[5*b+3]++;int x=k%W,y=k/W;if(x>=30+CDX&&x<=33+CDX&&y>=22+CDY&&y<=25+CDY)cv[b]++;}}if(cv[a]<CMIN)return -4600+cv[a];for(int i=0;i<NM;i++)if(i!=a&&st[i]>=0&&cv[i]>CMAX)return -4500-cv[i];
 w[5*a+4]=ce;F[9]=F[10]=24/t30;for(int i=0;i<NM;i++)if(st[i]>=0&&w[5*i+2]){for(int k=0;k<W*H;k++)zw[k]=9;draw(MT[st[i]],MS[st[i]],0,R[i],P[i],E,F,zw);for(int k=0;k<W*H;k++)if(zw[k]<8){int x=k%W,y=k/W;w[5*i]++;if(x>=17&&x<=46&&y>=13&&y<=34)w[5*i+1]++;}}
 double S=0,X=0,vm=0,f22=P[a][3]-(yaw+M_PI);while(f22>M_PI)f22-=2*M_PI;while(f22<-M_PI)f22+=2*M_PI;f22=fabs(f22);int an=anof(st[a]);static const int pt[12]={1000,750,800,750,750,800,1000,350,200,100,50,10};double ps=an==5?1200:pt[(int)(f22*12/M_PI)>11?11:(int)(f22*12/M_PI)];S=X=2*ps;
 for(int i=0;i<NM;i++){if(st[i]<0)continue;int tot=w[5*i+1]?w[5*i]*w[5*i+2]/w[5*i+1]:w[5*i]*4,cl=w[5*i+3];if(cl<4||tot<=0)continue;double f=.2+.8*(fmin(cl*PXK,768)-4)/764,v=fmin(1,(double)cl/tot),z=f*v*1000,xz=10*floor((10*floor((f*1000+5)/10)*v+5)/10);if(i==a){S+=2*z;X+=2*xz;vm=v;}else{S+=z;X+=xz;}}
 if(vm<.6)return S-3000;if(ex)*ex=X;for(int i=3;i<NM;i++)if(st[i]>=0&&i!=a){if(w[5*i+2]>3)S+=SHP;else{double h=atan2(P[i][0]-E[0],P[i][2]-E[2])-yaw;h-=2*M_PI*round(h/2/M_PI);S-=SHP*fmin(2,fabs(h));}}return S-pen;}
static __thread unsigned long long sd;static double U(){sd^=sd<<13;sd^=sd>>7;sd^=sd<<17;return (sd>>11)/9007199254740992.;}static double G(){return sqrt(-2*log(U()+1e-300))*cos(2*M_PI*U());}
static double FL[4]; // free box x0 x1 z0 z1
void setbox(const double*b){memcpy(FL,b,32);}
static int AM[2]={(1<<5)|(1<<3)|4,63};static int SY=0;void setanm(int r,int f,int sync){AM[0]=r;AM[1]=f;SY=sync;}
static int rmod(int i){int m=AM[i<3?0:1],a;do a=U()*6;while(!(m>>a&1));return A0[a]+(int)(U()*(A0[a+1]-A0[a]));}
static void fixs(double*q,int use,int a){if(SY)for(int i=0;i<NM;i++)if(use>>i&1)q[8+4*i]=q[8+4*a];}
static double PLO[3],PHI[3];void setpr(const double*a,const double*b){memcpy(PLO,a,24);memcpy(PHI,b,24);}
static int SYN=0;void setsyn(int d){SYN=d;}static void syn(double*z,int a,int use){if(!SYN)return;if(SYN==3){double d=(z[13]-z[5])/2;int b=a==1?2:a;double t=z[8+4*b]-A0[5];if(t<0)t=(int)z[8+4*b]%40;if(b==2){if(t+d>63)t=63-d;if(t+d<0)t=-d;z[16]=A0[5]+(int)t;z[8]=A0[5]+(int)(t+d);}else{if(t-d<0)t=d;if(t-d>63)t=63+d;z[8]=A0[5]+(int)t;z[16]=A0[5]+(int)(t-d);}return;}if(z[8+4*a]<A0[5])z[8+4*a]=A0[5]+(int)z[8+4*a]%30;for(int i=0;i<3;i++)if(i!=a&&(use>>i&1))z[8+4*i]=z[8+4*a];if(SYN>1){if(a==0)z[13]=z[5];else if(a==2)z[5]=z[13];else z[13]=z[5];}}
double anneal(int a,double*q,int use,double lo,double hi,int it,unsigned long long seed,int init,double*ex){sd=seed*7919+12345;for(int i=0;i<20;i++)U();int w[5*NM];double b[NV],c[NV],B=-1e9,C;
 if(init){memcpy(b,q,sizeof b);B=score(a,b,w,0);}
 else for(int k=0;k<600;k++){double z[NV]={0};z[0]=lo+(hi-lo)*U();z[1]=2*U()-1;double E[3],Pa[4];eye(z,E);for(int i=0;i<NM;i++)z[8+4*i]=-1;
   for(int n=0;n<NM;n++){int i=(n+a)%NM;double*m=z+5+4*i;if(!(use>>i&1))continue;m[3]=rmod(i);if(i==a){m[3]=A0[5]+(int)(U()*(A0[6]-A0[5]));}
     if(i<3){m[0]=PLO[i]+(PHI[i]-PLO[i])*U();if(n){double bd=1e9,bi=m[0];for(int t=0;t<12;t++){double r=PLO[i]+(PHI[i]-PLO[i])*U();double*p=PT[i][(int)r];double d=hypot(p[0]-Pa[0],p[2]-Pa[2]);if(d<bd){bd=d;bi=r;}}m[0]=bi;}}
     else if(i==4){m[0]=F2[0];m[1]=F2[1];m[2]=2*M_PI*U();}
     else{for(int t=0;t<4000;t++){if(n&&t<300){m[0]=Pa[0]+500*G();m[1]=Pa[2]+300*G();}else{m[0]=FL[0]+(FL[1]-FL[0])*U();m[1]=FL[2]+(FL[3]-FL[2])*U();}if(ok(m[0],m[1]))break;}m[2]=2*M_PI*U();}
     if(!n){posn(z,a,Pa);for(int t=0;t<600;t++){double d=hypot(Pa[0]-E[0],Pa[2]-E[2]),y=atan2(Pa[0]-E[0],Pa[2]-E[2]);int g=d>250&&d<900;
        if(g&&(use>>3&1)){double h=atan2(1750+300*(U()-.5)-E[0],700+600*(U()-.5)-E[2])-y;h-=2*M_PI*round(h/2/M_PI);g=fabs(h)<.36;}
        if(g&&(use>>4&1)){double h=atan2(F2[0]-E[0],F2[1]-E[2])-y;h-=2*M_PI*round(h/2/M_PI);g=fabs(h)<.36;}
        if(g)break;z[0]=lo+(hi-lo)*U();z[1]=2*U()-1;eye(z,E);m[0]=PLO[i]+(PHI[i]-PLO[i])*U();posn(z,a,Pa);}}}
   double D=hypot(Pa[0]-E[0],Pa[2]-E[2]);z[3]=atan2(Pa[0]-E[0],Pa[2]-E[2])+.1*G();z[4]=atan2(Pa[1]+130+60*G()-E[1],D);syn(z,a,use);fixs(z,use,a);double s=score(a,z,w,0);if(s>B){B=s;memcpy(b,z,sizeof b);}}
 memcpy(c,b,sizeof b);C=B;
 for(int n=0;n<it;n++){double z[NV],k=pow(10,-2.2*U());memcpy(z,c,sizeof z);double E[3],E2[3],Pa[4],Pb[4];eye(z,E);posn(z,a,Pa);
  int r=U()*10;
  if(r<3){if(U()<.7)z[0]=fmin(hi,fmax(lo,z[0]+.2*(hi-lo)*k*G()));if(U()<.5)z[1]=fmin(1,fmax(-1,z[1]+k*G()));}
  if(r==3||r==4||U()<.3){z[3]+=.1*k*G();z[4]+=.1*k*G();}
  if(r>4||U()<.2){int i=U()*NM;if(use>>i&1){double*m=z+5+4*i;if(i<3){if(U()<.7)m[0]=fmin(PHI[i],fmax(PLO[i],m[0]+60*k*G()));}else{double ox=m[0],oz=m[1];if(i==3&&U()<.7){m[0]+=300*k*G();m[1]+=300*k*G();if(!ok(m[0],m[1])){m[0]=ox;m[1]=oz;}}if(U()<.4)m[2]+=2*k*G();}
    if(U()<.35){int A=anof(m[3]);if(U()<.3&&(i!=a))m[3]=rmod(i);else{int L=A0[A+1]-A0[A],t=(int)m[3]-A0[A];t=((t+(int)lround(20*k*G()))%L+L)%L;m[3]=A0[A]+t;}}}}
  eye(z,E2);posn(z,a,Pb);z[3]+=atan2(Pb[0]-E2[0],Pb[2]-E2[2])-atan2(Pa[0]-E[0],Pa[2]-E[2]);z[4]+=atan2(Pb[1]+130-E2[1],hypot(Pb[0]-E2[0],Pb[2]-E2[2]))-atan2(Pa[1]+130-E[1],hypot(Pa[0]-E[0],Pa[2]-E[2]));
  syn(z,a,use);fixs(z,use,a);double v=score(a,z,w,0);double T=TP*(1-(double)n/it)+.05;if(v>C||U()<exp((v-C)/T)){C=v;memcpy(c,z,sizeof z);if(v>B){B=v;memcpy(b,z,sizeof z);}}}
 score(a,b,w,ex);memcpy(q,b,sizeof b);return B;}
