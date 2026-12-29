#include "rast3.c"
static double PT[3][1200][4];static int PN_[3];void setpath(int i,const double*p,int n){memcpy(PT[i],p,n*32);PN_[i]=n;}
static double RL[2000][3];static int RN;void setrail(const double*p,int n){memcpy(RL,p,n*24);RN=n;}
static double RLO=0,RHI=1;void setlim(double a,double b){RLO=a;RHI=b;}
static double DMAX=0,DM3[3]={1,1,1};void setdip(double d){DMAX=d;}void setmask(double a,double b,double c){DM3[0]=a;DM3[1]=b;DM3[2]=c;}
static double GMIN1=4,GMIN2=8;void setgap(double a,double b){GMIN1=a;GMIN2=b;}
static double AFREE=0; void setafree(double a){AFREE=a;}
static void pos(int i,double a,double*P){if(a<0)a=0;if(a>PN_[i]-1.001)a=PN_[i]-1.001;int k=(int)a;double f=a-k;for(int j=0;j<4;j++)P[j]=PT[i][k][j]+f*(PT[i][k+1][j]-PT[i][k][j]);}
// q: age[0..2] (0 HL,1 HR,2 LOW), rail, eyeoff, yaw,pit,phase(0..31),dip0..2
void eye(const double*q,double*E){double r=q[3];if(r<0)r=0;if(r>RN-1.001)r=RN-1.001;int k=(int)r;double f=r-k;for(int j=0;j<3;j++)E[j]=RL[k][j]+f*(RL[k+1][j]-RL[k][j]);E[1]+=q[4];}
double score(int a,const double*q,int*w,double*res){double E[3],D[3][4],R[3][2];eye(q,E);int st=((int)floor(q[7])%32+32)%32;
 double yaw=q[5],pit=q[6],cy=cos(yaw),sy=sin(yaw),cp=cos(pit),sp=sin(pit);double F[11]={-cy,0,sy,-sp*sy,cp,-sp*cy,cp*sy,sp,cp*cy,0,0};
 static __thread float zt[W*H],zp[3][W*H],zw[W*H];double t15=tan(M_PI/12),t30=tan(M_PI/6);memset(w,0,60);if(res)*res=0;
 for(int i=0;i<3;i++){pos(i,q[i],D[i]);D[i][1]-=q[8+i];R[i][0]=cos(D[i][3]);R[i][1]=sin(D[i][3]);for(int k=0;k<W*H;k++)zp[i][k]=9;}
 F[9]=F[10]=24/t15;draw(MT[st],MS[st],0,R[a],D[a],E,F,zp[a]);int px=0,ce=0;for(int k=0;k<W*H;k++)if(zp[a][k]<8){px++;int x=k%W,y=k/W;if(x>=30&&x<=33&&y>=22&&y<=25)ce++;}
 double pd=D[a][3]-(yaw+M_PI);while(pd>M_PI)pd-=2*M_PI;while(pd<-M_PI)pd+=2*M_PI;double pen=0;if(fabs(pd)>.2600)pen=300+2000*(fabs(pd)-.26);
 if(!ce||px<100)return px-5000+(ce?500:0)-pen;
 for(int i=0;i<3;i++)if(i!=a)draw(MT[st],MS[st],0,R[i],D[i],E,F,zp[i]);
 for(int k=0;k<W*H;k++)zt[k]=9;draw(TT,TN,TC,0,0,E,F,zt);
 int cn[3]={0,0,0};for(int k=0;k<W*H;k++){int b=-1;float z=zt[k];for(int i=0;i<3;i++){if(zp[i][k]<8)w[5*i+2]++;if(zp[i][k]<z){z=zp[i][k];b=i;}}if(b>=0){w[5*b+3]++;int x=k%W,y=k/W;if(x>=31&&x<=32&&y>=23&&y<=24)cn[b]++;}}
 for(int i=0;i<3;i++)if(i!=a&&cn[i]>=cn[a]&&cn[i]>0){if(res)*res=0;return 1000-300*cn[i]+100*cn[a];}if(!cn[a]){return 900;}
 w[5*a+4]=ce;F[9]=F[10]=24/t30;for(int i=0;i<3;i++)if(w[5*i+2]){for(int k=0;k<W*H;k++)zw[k]=9;draw(MT[st],MS[st],0,R[i],D[i],E,F,zw);for(int k=0;k<W*H;k++)if(zw[k]<8){int x=k%W,y=k/W;w[5*i]++;if(x>=17&&x<=46&&y>=13&&y<=34)w[5*i+1]++;}}
 double S=2000,X=2000,vm=0;for(int i=0;i<3;i++){int tot=w[5*i+1]?w[5*i]*w[5*i+2]/w[5*i+1]:w[5*i]*4,cl=w[5*i+3];if(cl<4||tot<=0)continue;double f=.2+.8*(fmin(cl,768)-4)/764,v=fmin(1,(double)cl/tot),z=f*v*1000,xz=10*floor((10*floor((f*1000+5)/10)*v+5)/10);if(i==a){S+=2*z;X+=2*xz;vm=v;}else{S+=z;X+=xz;}}
 if(vm<.6)return S-3000-pen;if(res)*res=X;return S-pen;}
static __thread unsigned long long sd;static double U(){sd^=sd<<13;sd^=sd>>7;sd^=sd<<17;return (sd>>11)/9007199254740992.;}static double G(){return sqrt(-2*log(U()+1e-300))*cos(2*M_PI*U());}
static double FG1=-1,FG2=0;void setfix(double a,double b){FG1=a;FG2=b;}
static double RATE=0,ZOFF=0;void setzoff(double z){ZOFF=z;}void setrate(double r){RATE=r;}
static void lim(double*q){double m=RHI<RN-1.01?RHI:RN-1.01;q[3]=fmin(m,fmax(RLO,q[3]));q[4]=fmin(136,fmax(64,q[4]));for(int i=0;i<3;i++){q[i]=fmin(PN_[i]-2,fmax(5,q[i]));q[8+i]=fmin(DMAX*DM3[i],fmax(0,q[8+i]));}
 if(FG1>=0){q[1]=q[2]+FG2;q[0]=q[1]+FG1;}
 if(q[1]<q[2]+GMIN2)q[1]=q[2]+GMIN2;if(q[0]<q[1]+GMIN1)q[0]=q[1]+GMIN1;if(RATE>0){double z=-2641.5+RATE*q[2]+ZOFF;int l=0,h=RN-1;while(h-l>1){int m2=(l+h)/2;if(RL[m2][2]<z)l=m2;else h=m2;}if(q[3]<h)q[3]=h;}}
static void aim(int a,double*q,double s){double E[3],P[4];eye(q,E);pos(a,q[a],P);P[1]-=q[8+a];double d=hypot(P[0]-E[0],P[2]-E[2]);q[5]=atan2(P[0]-E[0],P[2]-E[2])+s*G();q[6]=atan2(P[1]+20-E[1],d)+s*G();}
double anneal(int a,double*q,int it,unsigned long long seed,int warm,double*xo){sd=seed*7919+12345;for(int i=0;i<20;i++)U();int w[15];double b[11],B=-1e9,c[11],C;
 if(!warm){for(int k=0;k<4000;k++){double z[11];z[3]=RLO+(RHI-RLO)*U();z[4]=64+72*U();z[7]=32*U();for(int i=0;i<3;i++)z[8+i]=U()<.5?0:DMAX*U();double E[3];eye(z,E);double zz=E[2]+300+400*U();
   for(int i=0;i<3;i++){double t=zz+(i==a?0:250*G());int k0=5;while(k0<PN_[i]-3&&PT[i][k0][2]>t)k0++;z[i]=k0;}lim(z);aim(a,z,.1);double v=score(a,z,w,0);if(v>B){B=v;memcpy(b,z,88);}}}
 else{memcpy(b,q,88);lim(b);B=score(a,b,w,0);}
 memcpy(c,b,88);C=B;
 for(int i=0;i<it;i++){double z[11],k=pow(10,-2*U());memcpy(z,c,88);if(U()<.35){double dz=G()*k*20;for(int j=0;j<3;j++)z[j]+=dz;}
  for(int j=0;j<3;j++)if(U()<.3)z[j]+=30*k*G();if(U()<.3)z[3]+=40*k*G();if(U()<.3)z[4]+=20*k*G();if(U()<.2)z[7]+=6*k*G();for(int j=0;j<3;j++)if(DMAX>0&&U()<.2)z[8+j]=U()<.2?DMAX*U():z[8+j]+40*k*G();
  lim(z);if(U()<.5){double E[3],E2[3],P[4],Q[4];eye(c,E);eye(z,E2);pos(a,c[a],P);pos(a,z[a],Q);P[1]-=c[8+a];Q[1]-=z[8+a];z[5]+=atan2(Q[0]-E2[0],Q[2]-E2[2])-atan2(P[0]-E[0],P[2]-E[2]);z[6]+=atan2(Q[1]-E2[1],hypot(Q[0]-E2[0],Q[2]-E2[2]))-atan2(P[1]-E[1],hypot(P[0]-E[0],P[2]-E[2]));}
  if(U()<.6)z[5]+=.06*k*G();if(U()<.6)z[6]+=.06*k*G();
  double v=score(a,z,w,0);if(v>C||U()<exp((v-C)/(40.*(1-(double)i/it)+.01))){C=v;memcpy(c,z,88);if(v>B){B=v;memcpy(b,z,88);}}}
 memcpy(q,b,88);score(a,b,w,xo);return B;}
// ---- item simulator. frame t: 0 = photo; zubat ages at photo qa[3]; eye path ez(t)
static double EV[400][3],CV[400][3];static int NE;void seteye(const double*e,const double*v,int n){memcpy(EV,e,n*24);memcpy(CV,v,n*24);NE=n;} // index = steps before photo
static double COY=19.09,CRR=72.6;void setcol(double a,double b){COY=a;CRR=b;}
// throws: tb (steps before photo), yaw, pitch, type(0 apple 1 ball). out dips[3], hits[3], last hit step
int items(const double*qa,const double*th,int nt,double*dip,int*hits,int*first){double P[8][3],V[8][3];int al[8]={0},st[3]={0,0,0};double d[3]={0,0,0},ac[3]={0,0,0};int n=0;for(int i=0;i<3;i++)hits[i]=0,first[i]=-1;int tm=0;for(int i=0;i<nt;i++)if(th[4*i]>tm)tm=th[4*i];
 for(int t=tm;t>0;t--){ // step from t to t-1
  double Z[3][4];for(int i=0;i<3;i++){pos(i,qa[i]-t+1,Z[i]);}
  // dip processes
  for(int i=0;i<3;i++){if(st[i]==1){d[i]+=9.9;ac[i]+=9.9;if(ac[i]>=120){st[i]=2;ac[i]=0;d[i]-=9.9;ac[i]+=9.9;}}else if(st[i]==2){d[i]-=9.9;ac[i]+=9.9;if(ac[i]>=120)st[i]=0;}Z[i][1]+=COY-d[i];}
  for(int k=0;k<nt;k++)if((int)th[4*k]==t){double y=th[4*k+1],p=th[4*k+2],D=1837;double x=cos(p)*sin(y)*D,yy=sin(p)*D+100,z=cos(p)*cos(y)*D,l=50/sqrt(x*x+yy*yy+z*z);V[k][0]=x*l+CV[t][0];V[k][1]=yy*l+CV[t][1];V[k][2]=z*l+CV[t][2];memcpy(P[k],EV[t],24);al[k]=1;}
  for(int k=0;k<nt;k++)if(al[k]){double v[3],s=0;for(int j=0;j<3;j++){v[j]=V[k][j]*.5;s+=v[j]*v[j];}s=sqrt(s);for(int j=0;j<3;j++)v[j]/=s;double best=s;int b=-1;
   for(int i=0;i<3;i++){double e[3],dd=0,f=0;for(int j=0;j<3;j++){e[j]=Z[i][j]-P[k][j];dd+=e[j]*e[j];f+=e[j]*v[j];}if(f<=0)continue;double h=CRR*CRR-(dd-f*f);if(h<0)continue;double u=f-sqrt(h);if(u<best){best=u;b=i;}}
   if(b>=0){double q[3],nn[3],l=0;for(int j=0;j<3;j++){q[j]=P[k][j]+best*v[j];nn[j]=q[j]-Z[b][j];l+=nn[j]*nn[j];}l=sqrt(l);double dt=0;for(int j=0;j<3;j++){nn[j]/=l;dt+=nn[j]*v[j];}double w[3],m=0;for(int j=0;j<3;j++){w[j]=(v[j]-2*dt*nn[j])*s*.5;}w[1]-=.6;for(int j=0;j<3;j++)m+=w[j]*w[j];if(sqrt(m)<10)for(int j=0;j<3;j++)w[j]=nn[j]*10;
    hits[b]++;if(first[b]<0)first[b]=t;st[b]=1;ac[b]=0;for(int j=0;j<3;j++){V[k][j]=w[j];P[k][j]=q[j]+w[j]*.5;}if(th[4*k+3]>.5)al[k]=0;n++;}
   else{V[k][1]-=.6;for(int j=0;j<3;j++)P[k][j]+=V[k][j]*.5;}}}
 memcpy(dip,d,24);return n;}
