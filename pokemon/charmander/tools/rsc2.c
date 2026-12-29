#include "rast3.c"
#define NM 6
#define NV (5+4*NM)
static double RP[4096][3],RL_[4096][3];static int RN;void setrail(const double*a,const double*b,int n){RN=n;memcpy(RP,a,24*n);memcpy(RL_,b,24*n);}
static double PT[3][1024][4];static int PN_[3];void setpath(int i,const double*a,int n){PN_[i]=n;memcpy(PT[i],a,32*n);}
static float*GR;static unsigned char*GB;static int GW,GH;static double X0,Z0,GS;
void setgrid(const float*g,const unsigned char*b,int w,int h,double x0,double z0,double s){GR=(float*)g;GB=(unsigned char*)b;GW=w;GH=h;X0=x0;Z0=z0;GS=s;}
static double gy(double x,double z){double a=(x-X0)/GS,b=(z-Z0)/GS;if(a<0)a=0;if(b<0)b=0;if(a>GW-2)a=GW-2;if(b>GH-2)b=GH-2;int i=a,j=b;double f=a-i,g=b-j;float*q=GR+j*GW+i;return (q[0]*(1-f)+q[1]*f)*(1-g)+(q[GW]*(1-f)+q[GW+1]*f)*g;}
static int ok(double x,double z){int i=lround((x-X0)/GS),j=lround((z-Z0)/GS);return i>=0&&j>=0&&i<GW&&j<GH&&GB[j*GW+i];}
// q: 0 rail 1 lat(-1..1) 2 - 3 yaw 4 pit ; per mon a,b,c,model ; runners 0..2: a=path idx ; free 3,4: x,z,yaw
static int A0[11];void setan(const int*a){memcpy(A0,a,44);}
static int anof(int m){int a=0;while(a<9&&m>=A0[a+1])a++;return a;}
void eye(const double*q,double*E){double r=q[0];if(r<0)r=0;if(r>RN-1.001)r=RN-1.001;int i=r;double f=r-i;for(int k=0;k<3;k++)E[k]=RP[i][k]*(1-f)+RP[i+1][k]*f+q[1]*(RL_[i][k]*(1-f)+RL_[i+1][k]*f);}
static double MIND=0;void setmind(double d){MIND=d;}
void posn(const double*q,int i,double*P){const double*m=q+5+4*i;if(i<0){double r=m[0];if(r<0)r=0;if(r>PN_[i]-1)r=PN_[i]-1;int j=lround(r);memcpy(P,PT[i][j],32);}else{P[0]=m[0];P[2]=m[1];P[1]=gy(m[0],m[1]);P[3]=m[2];}}
static double PXK=.945;void setpx(double a){PXK=a;}
static double CARTD=0;void setcart(double d){CARTD=d;}
#define CS 6
typedef struct{double k[12];float z[W*H];int w0,w1,w2,ce;}CE;static __thread CE cm[NM][CS];static __thread int cp_[NM];static __thread double tk[CS][5];static __thread float tz[CS][W*H];static __thread int tp;static __thread int ini=0;
static CE*getm(int i,const double*E,double yaw,double pit,const double*F,const double*P,int st){double k[12]={E[0],E[1],E[2],yaw,pit,P[0],P[1],P[2],P[3],st,1,0};for(int c=0;c<CS;c++)if(!memcmp(k,cm[i][c].k,sizeof k))return &cm[i][c];
 CE*q=&cm[i][cp_[i]];cp_[i]=(cp_[i]+1)%CS;memcpy(q->k,k,sizeof k);double G[11];memcpy(G,F,sizeof G);double R[2]={cos(P[3]),sin(P[3])};G[9]=G[10]=24/tan(M_PI/12);for(int x=0;x<W*H;x++)q->z[x]=9;draw(MT[st],MS[st],0,R,P,E,G,q->z);
 q->w0=q->w1=q->w2=q->ce=0;int edge=0;for(int k2=0;k2<W*H;k2++)if(q->z[k2]<8){int x=k2%W,y=k2/W;q->w2++;if(x>=30&&x<=33&&y>=22&&y<=25)q->ce++;if(x==0||x==W-1||y==0||y==H-1)edge=1;}
 if(q->w2){if(!edge){q->w0=q->w1=1;}else{float zw[W*H];G[9]=G[10]=24/tan(M_PI/6);for(int x=0;x<W*H;x++)zw[x]=9;draw(MT[st],MS[st],0,R,P,E,G,zw);for(int k2=0;k2<W*H;k2++)if(zw[k2]<8){int x=k2%W,y=k2/W;q->w0++;if(x>=17&&x<=46&&y>=13&&y<=34)q->w1++;}}}
 return q;}
static const float*gett(const double*E,double yaw,double pit,const double*F){double k[5]={E[0],E[1],E[2],yaw,pit};for(int c=0;c<CS;c++)if(!memcmp(k,tk[c],sizeof k))return tz[c];int c=tp;tp=(tp+1)%CS;memcpy(tk[c],k,sizeof k);for(int x=0;x<W*H;x++)tz[c][x]=9;double G[11];memcpy(G,F,sizeof G);G[9]=G[10]=24/tan(M_PI/12);draw(TT,TN,TC,0,0,E,G,tz[c]);return tz[c];}
double score(int a,const double*q,int*w,double*ex){double E[3];eye(q,E);double yaw=q[3],pit=q[4],cy=cos(yaw),sy=sin(yaw),cp=cos(pit),sp=sin(pit);
 double F[11]={-cy,0,sy,-sp*sy,cp,-sp*cy,cp*sy,sp,cp*cy,0,0},P[NM][4];int st[NM];CE*c[NM];memset(w,0,4*5*NM);if(ex)*ex=0;
 for(int i=0;i<NM;i++){st[i]=(int)q[8+4*i];if(st[i]>=0)posn(q,i,P[i]);} if(st[a]<0)return -9999;
 c[a]=getm(a,E,yaw,pit,F,P[a],st[a]);if(!c[a]->ce||c[a]->w2<150)return c[a]->w2-5000+(c[a]->ce?500:0);
 double pen=0;for(int i=0;i<NM;i++)if(st[i]>=0){double de=hypot(P[i][0]-E[0],P[i][2]-E[2]);if(de<CARTD)pen+=5*(CARTD-de);for(int j=0;j<i;j++)if(st[j]>=0){double d=sqrt((P[i][0]-P[j][0])*(P[i][0]-P[j][0])+(P[i][1]-P[j][1])*(P[i][1]-P[j][1])+(P[i][2]-P[j][2])*(P[i][2]-P[j][2]));if(d<MIND)pen+=5*(MIND-d);}}
 for(int i=0;i<NM;i++)if(i!=a&&st[i]>=0)c[i]=getm(i,E,yaw,pit,F,P[i],st[i]);
 const float*zt=gett(E,yaw,pit,F);
 for(int k=0;k<W*H;k++){int b=-1;float z=zt[k];for(int i=0;i<NM;i++)if(st[i]>=0&&c[i]->z[k]<z){z=c[i]->z[k];b=i;}if(b>=0)w[5*b+3]++;}
 for(int i=0;i<NM;i++)if(st[i]>=0){w[5*i]=c[i]->w0;w[5*i+1]=c[i]->w1;w[5*i+2]=c[i]->w2;w[5*i+4]=c[i]->ce;}
 double S=0,X=0,vm=0,f22=P[a][3]-(yaw+M_PI);while(f22>M_PI)f22-=2*M_PI;while(f22<-M_PI)f22+=2*M_PI;f22=fabs(f22);int an=anof(st[a]);static const int pt[12]={1000,750,800,750,750,800,1000,350,200,100,50,10};double ps=an==8?1200:pt[(int)(f22*12/M_PI)>11?11:(int)(f22*12/M_PI)];S=X=2*ps;
 for(int i=0;i<NM;i++){if(st[i]<0)continue;int tot=w[5*i+1]?w[5*i]*w[5*i+2]/w[5*i+1]:w[5*i]*4,cl=w[5*i+3];if(cl<4||tot<=0)continue;double f=.2+.8*(fmin(cl*PXK,768)-4)/764,v=fmin(1,(double)cl/tot),z=f*v*1000,xz=10*floor((10*floor((f*1000+5)/10)*v+5)/10);if(i==a){S+=2*z;X+=2*xz;vm=v;}else{S+=z;X+=xz;}}
 if(vm<.6)return S-3000;if(ex)*ex=X;return S-pen;}
static __thread unsigned long long sd;static double U(){sd^=sd<<13;sd^=sd>>7;sd^=sd<<17;return (sd>>11)/9007199254740992.;}static double G(){return sqrt(-2*log(U()+1e-300))*cos(2*M_PI*U());}
static double FL[4]; // free box x0 x1 z0 z1
void setbox(const double*b){memcpy(FL,b,32);}
static int AM[2]={1023,1023};static int SY=0;void setanm(int r,int f,int sync){AM[0]=r;AM[1]=f;SY=sync;}
static int rmod(int i){int m=AM[i<0?0:1],a;do a=U()*10;while(!(m>>a&1));return A0[a]+(int)(U()*(A0[a+1]-A0[a]));}
static void fixs(double*q,int use,int a){if(SY)for(int i=0;i<NM;i++)if(use>>i&1)q[8+4*i]=q[8+4*a];}
static double PLO[3],PHI[3];void setpr(const double*a,const double*b){memcpy(PLO,a,24);memcpy(PHI,b,24);}
double anneal(int a,double*q,int use,double lo,double hi,int it,unsigned long long seed,int init,double*ex){sd=seed*7919+12345;for(int i=0;i<20;i++)U();int w[5*NM];double b[NV],c[NV],B=-1e9,C;
 if(init){memcpy(b,q,sizeof b);B=score(a,b,w,0);}
 else for(int k=0;k<600;k++){double z[NV]={0};z[0]=lo+(hi-lo)*U();z[1]=2*U()-1;double E[3],Pa[4];eye(z,E);for(int i=0;i<NM;i++)z[8+4*i]=-1;
   for(int n=0;n<NM;n++){int i=(n+a)%NM;double*m=z+5+4*i;if(!(use>>i&1))continue;m[3]=rmod(i);if(i==a){m[3]=A0[8]+(int)(U()*(A0[9]-A0[8]));}
     if(i<0){m[0]=PLO[i]+(PHI[i]-PLO[i])*U();if(n){double bd=1e9,bi=m[0];for(int t=0;t<12;t++){double r=PLO[i]+(PHI[i]-PLO[i])*U();double*p=PT[i][(int)r];double d=hypot(p[0]-Pa[0],p[2]-Pa[2]);if(d<bd){bd=d;bi=r;}}m[0]=bi;}}
     else{for(int t=0;t<50;t++){if(n){m[0]=Pa[0]+300*G();m[1]=Pa[2]+300*G();}else{m[0]=FL[0]+(FL[1]-FL[0])*U();m[1]=FL[2]+(FL[3]-FL[2])*U();}if(ok(m[0],m[1]))break;}m[2]=2*M_PI*U();}
     if(!n){posn(z,a,Pa);for(int t=0;t<20&&hypot(Pa[0]-E[0],Pa[2]-E[2])>1500;t++){z[0]=lo+(hi-lo)*U();eye(z,E);}}}
   double D=hypot(Pa[0]-E[0],Pa[2]-E[2]);z[3]=atan2(Pa[0]-E[0],Pa[2]-E[2])+.1*G();z[4]=atan2(Pa[1]+130+60*G()-E[1],D);fixs(z,use,a);double s=score(a,z,w,0);if(s>B){B=s;memcpy(b,z,sizeof b);}}
 memcpy(c,b,sizeof b);C=B;
 for(int n=0;n<it;n++){double z[NV],k=pow(10,-2.2*U());memcpy(z,c,sizeof z);double E[3],E2[3],Pa[4],Pb[4];eye(z,E);posn(z,a,Pa);
  int r=U()*10;
  if(r<3){if(U()<.7)z[0]=fmin(hi,fmax(lo,z[0]+.2*(hi-lo)*k*G()));if(U()<.5)z[1]=fmin(1,fmax(-1,z[1]+k*G()));}
  if(r==3||r==4||U()<.3){z[3]+=.1*k*G();z[4]+=.1*k*G();}
  if(r>4||U()<.2){int i=U()*NM;if(use>>i&1){double*m=z+5+4*i;if(i<0){if(U()<.7)m[0]=fmin(PHI[i],fmax(PLO[i],m[0]+60*k*G()));}else{double ox=m[0],oz=m[1];if(U()<.7){m[0]+=300*k*G();m[1]+=300*k*G();if(!ok(m[0],m[1])){m[0]=ox;m[1]=oz;}}if(U()<.4)m[2]+=2*k*G();}
    if(U()<.35){int A=anof(m[3]);if(U()<.3&&(i!=a))m[3]=rmod(i);else{int L=A0[A+1]-A0[A],t=(int)m[3]-A0[A];t=((t+(int)lround(20*k*G()))%L+L)%L;m[3]=A0[A]+t;}}}}
  eye(z,E2);posn(z,a,Pb);z[3]+=atan2(Pb[0]-E2[0],Pb[2]-E2[2])-atan2(Pa[0]-E[0],Pa[2]-E[2]);z[4]+=atan2(Pb[1]+130-E2[1],hypot(Pb[0]-E2[0],Pb[2]-E2[2]))-atan2(Pa[1]+130-E[1],hypot(Pa[0]-E[0],Pa[2]-E[2]));
  fixs(z,use,a);double v=score(a,z,w,0);double T=60.*pow(1-(double)n/it,2)+.05;if(v>C||U()<exp((v-C)/T)){C=v;memcpy(c,z,sizeof z);if(v>B){B=v;memcpy(b,z,sizeof z);}}}
 score(a,b,w,ex);memcpy(q,b,sizeof b);return B;}
