#include "emu/rast3.c"
#include <time.h>
// states table per mon (0=A,1=B): mesh,x,y,z,yaw
static int NS[2];static const double*SX[2];static const int*SM[2];
void sets(int a,int n,const int*m,const double*x){NS[a]=n;SM[a]=m;SX[a]=x;}
static const double*EG;static int EM,EC;static double M0,DM; // EG[c][m][3]
void sete3(const double*g,int c,int m,double m0,double dm){EG=g;EC=c;EM=m;M0=m0;DM=dm;}
void eyeat(double m,double c,double b,double*E){double u=(m-M0)/DM;int i=(int)u;if(i<0)i=0;if(i>EM-2)i=EM-2;double f=u-i,w=c*(EC-1);int j=(int)w;if(j<0)j=0;if(j>EC-2)j=EC-2;double g=w-j;
 for(int k=0;k<3;k++){const double*p=EG+3*(j*EM+i),*q=p+3*EM;E[k]=(1-g)*((1-f)*p[k]+f*p[3+k])+g*((1-f)*q[k]+f*q[3+k]);}E[1]+=b;}
static const double PT[12]={1000,900,800,700,600,500,500,350,200,100,50,10};
// q: m,cp,bob,yaw,pit ; st[2]
double score(int a,const double*q,const int*st,int*w,double*res){double E[3];eyeat(q[0],q[1],q[2],E);double yaw=q[3],pit=q[4],cy=cos(yaw),sy=sin(yaw),cp=cos(pit),sp=sin(pit);
 double F[11]={-cy,0,sy,-sp*sy,cp,-sp*cy,cp*sy,sp,cp*cy,0,0},R[2][2],K[2][4];int ms[2];static float zt[W*H],zp[2][W*H],zw[W*H];
 memset(w,0,40);if(res)*res=0;for(int i=0;i<2;i++){const double*x=SX[i]+4*st[i];ms[i]=SM[i][st[i]];memcpy(K[i],x,32);R[i][0]=cos(x[3]);R[i][1]=sin(x[3]);for(int k=0;k<W*H;k++)zp[i][k]=9;}
 double an=K[a][3]-(yaw+M_PI);an=fabs(remainder(an,2*M_PI))*180/M_PI;double pose=PT[(int)(an/15)>11?11:(int)(an/15)],ps=pose-(an>14.5?6*(an-14.5):0);
 if(an>60)return -4000-an;
 F[9]=C15*24;F[10]=C15*24;draw(MT[ms[a]],MS[ms[a]],0,R[a],K[a],E,F,zp[a]);int px=0,ce=0;for(int k=0;k<W*H;k++)if(zp[a][k]<8){px++;int x=k%W,y=k/W;if(x>=30&&x<=33&&y>=22&&y<=25)ce++;}
 if(!ce||px<100)return px-3000+(ce?500:0);
 int b=1-a;draw(MT[ms[b]],MS[ms[b]],0,R[b],K[b],E,F,zp[b]);
 for(int k=0;k<W*H;k++)zt[k]=9;draw(TT,TN,TC,0,0,E,F,zt);
 for(int k=0;k<W*H;k++){int bb=-1;float z=zt[k];for(int i=0;i<2;i++){if(zp[i][k]<8)w[5*i+2]++;if(zp[i][k]<z){z=zp[i][k];bb=i;}}if(bb>=0)w[5*bb+3]++;}
 w[5*a+4]=ce;F[9]=F[10]=24*C30;for(int i=0;i<2;i++)if(w[5*i+2]){for(int k=0;k<W*H;k++)zw[k]=9;draw(MT[ms[i]],MS[ms[i]],0,R[i],K[i],E,F,zw);for(int k=0;k<W*H;k++)if(zw[k]<8){int x=k%W,y=k/W;w[5*i]++;if(x>=17&&x<=46&&y>=13&&y<=34)w[5*i+1]++;}}
 double S=2*ps,X=2*pose,vm=0;for(int i=0;i<2;i++){int tot=w[5*i+1]?w[5*i]*w[5*i+2]/w[5*i+1]:w[5*i]*4,cl=w[5*i+3];if(cl<4||tot<=0)continue;double f=.2+.8*(fmin(cl,768)-4)/764,v=fmin(1,(double)cl/tot),z=f*v*1000,xz=10*floor((10*floor((f*1000+5)/10)*v+5)/10);if(i==a){S+=(v>.97?2*xz-.0+.01*z-10:2*z);X+=2*xz;vm=v;}else{S+=z;X+=xz;}}
 if(vm<.65)return S-3000;if(res)*res=X;return S;}
static unsigned long long sd;static double U(){sd^=sd<<13;sd^=sd>>7;sd^=sd<<17;return (sd>>11)/9007199254740992.;}static double G(){return sqrt(-2*log(U()+1e-300))*cos(2*M_PI*U());}
void seed(unsigned long long s){sd=s*7919+12345;for(int i=0;i<20;i++)U();}
// lo/hi: m,cp,bob ; sa/sb ranges for states [lo,hi) of A,B
int search(int a,unsigned long long s,double secs,const double*lo,const double*hi,const int*r0,const int*r1,int it,double T0,double*out,int cap){seed(s);struct timespec t0,t;clock_gettime(CLOCK_MONOTONIC,&t0);int n=0,w[10];
 while(n<cap){clock_gettime(CLOCK_MONOTONIC,&t);if(t.tv_sec-t0.tv_sec>secs)break;double b[5],B=-1e9,q[5];int st[2],bs[2];
  for(int k=0;k<200;k++){for(int j=0;j<3;j++)q[j]=lo[j]+(hi[j]-lo[j])*U();for(int j=0;j<2;j++)st[j]=r0[j]+(int)((r1[j]-r0[j])*U());double E[3];eyeat(q[0],q[1],q[2],E);const double*x=SX[a]+4*st[a],*y=SX[1-a]+4*st[1-a];double d=hypot(x[0]-E[0],x[2]-E[2]);if(d>700||d<200)continue;
   double y1=atan2(x[0]-E[0],x[2]-E[2]),y2=remainder(atan2(y[0]-E[0],y[2]-E[2])-y1,2*M_PI);if(fabs(y2)>.9)continue;q[3]=y1+U()*.5*y2+.05*G();q[4]=atan2(x[1]+40-E[1],d)+.1*G();double z=score(a,q,st,w,0);if(z>B){B=z;memcpy(b,q,40);memcpy(bs,st,8);}}
  if(B<0)continue;double c[5],C=B;int cs[2];memcpy(c,b,40);memcpy(cs,bs,8);
  for(int i=0;i<it;i++){double z[5],k=pow(10,-2*U());memcpy(z,c,40);memcpy(st,cs,8);
   if(U()<.4)z[0]+=.02*k*G();if(U()<.4)z[1]+=.2*k*G();if(U()<.3)z[2]+=10*k*G();for(int j=0;j<3;j++)z[j]=fmin(hi[j],fmax(lo[j],z[j]));
   if(U()<.3)st[0]+=round(8*k*G());if(U()<.3)st[1]+=round(8*k*G());for(int j=0;j<2;j++){if(st[j]<r0[j])st[j]=r0[j];if(st[j]>=r1[j])st[j]=r1[j]-1;}
   double E[3],E2[3];eyeat(c[0],c[1],c[2],E);eyeat(z[0],z[1],z[2],E2);const double*x=SX[a]+4*cs[a],*y=SX[a]+4*st[a];if(U()<.7){z[3]+=remainder(atan2(y[0]-E2[0],y[2]-E2[2])-atan2(x[0]-E[0],x[2]-E[2]),2*M_PI);z[4]+=atan2(y[1]-E2[1],hypot(y[0]-E2[0],y[2]-E2[2]))-atan2(x[1]-E[1],hypot(x[0]-E[0],x[2]-E[2]));}
   if(U()<.6)z[3]+=.06*k*G();if(U()<.6)z[4]+=.06*k*G();
   double v=score(a,z,st,w,0);if(v>C||U()<exp((v-C)/(T0*(1-(double)i/it)+.01))){C=v;memcpy(c,z,40);memcpy(cs,st,8);if(v>B){B=v;memcpy(b,z,40);memcpy(bs,st,8);}}}
  double r;score(a,b,bs,w,&r);double*o=out+12*n++;memcpy(o,b,40);o[5]=bs[0];o[6]=bs[1];o[7]=r;o[8]=B;o[9]=w[5*a+3];o[10]=w[5*(1-a)+3];}
 return n;}
double polish(int a,double*q,int*st,int it,double T0,double sc,const double*lo,const double*hi,const int*r0,const int*r1){int w[10];double c[5],b[5],C=score(a,q,st,w,0),B=C;int cs[2],bs[2];memcpy(c,q,40);memcpy(b,q,40);memcpy(cs,st,8);memcpy(bs,st,8);
 for(int i=0;i<it;i++){double z[5],k=sc*pow(10,-2.5*U());int s[2];memcpy(z,c,40);memcpy(s,cs,8);if(U()<.5)z[0]+=.01*k*G();if(U()<.5)z[1]+=.1*k*G();if(U()<.4)z[2]+=10*k*G();for(int j=0;j<3;j++)z[j]=fmin(hi[j],fmax(lo[j],z[j]));
  if(U()<.15)for(int j=0;j<2;j++){s[j]+=(int)(3*U())-1;if(s[j]<r0[j])s[j]=r0[j];if(s[j]>=r1[j])s[j]=r1[j]-1;}
  double E[3],E2[3];eyeat(c[0],c[1],c[2],E);eyeat(z[0],z[1],z[2],E2);const double*x=SX[a]+4*cs[a],*y=SX[a]+4*s[a];
  if(U()<.8){z[3]+=remainder(atan2(y[0]-E2[0],y[2]-E2[2])-atan2(x[0]-E[0],x[2]-E[2]),2*M_PI);z[4]+=atan2(y[1]-E2[1],hypot(y[0]-E2[0],y[2]-E2[2]))-atan2(x[1]-E[1],hypot(x[0]-E[0],x[2]-E[2]));}
  if(U()<.6)z[3]+=.03*k*G();if(U()<.6)z[4]+=.03*k*G();double v=score(a,z,s,w,0);if(v>=C||U()<exp((v-C)/(T0*(1-(double)i/it)+.01))){C=v;memcpy(c,z,40);memcpy(cs,s,8);if(v>B){B=v;memcpy(b,z,40);memcpy(bs,s,8);}}}
 memcpy(q,b,40);memcpy(st,bs,8);return B;}
int cloud(int a,const double*q0,const int*st,int it,double sc,int thr,const double*lo,const double*hi,double*out,int cap){int w[10],n=0;double c[5];memcpy(c,q0,40);double r;double C=score(a,c,st,w,&r);
 for(int i=0;i<it&&n<cap;i++){double z[5],k=sc*pow(10,-2*U());memcpy(z,c,40);if(U()<.5)z[0]+=.01*k*G();if(U()<.5)z[1]+=.1*k*G();if(U()<.4)z[2]+=10*k*G();for(int j=0;j<3;j++)z[j]=fmin(hi[j],fmax(lo[j],z[j]));
  double E[3],E2[3];eyeat(c[0],c[1],c[2],E);eyeat(z[0],z[1],z[2],E2);const double*x=SX[a]+4*st[a];
  if(U()<.8){z[3]+=remainder(atan2(x[0]-E2[0],x[2]-E2[2])-atan2(x[0]-E[0],x[2]-E[2]),2*M_PI);z[4]+=atan2(x[1]-E2[1],hypot(x[0]-E2[0],x[2]-E2[2]))-atan2(x[1]-E[1],hypot(x[0]-E[0],x[2]-E[2]));}
  if(U()<.6)z[3]+=.02*k*G();if(U()<.6)z[4]+=.02*k*G();double v=score(a,z,st,w,&r);if(v>=C||U()<exp((v-C)/1.5)){C=v;memcpy(c,z,40);}
  if(w[5*(1-a)+3]>=thr&&v>4300){double*o=out+12*n++;memcpy(o,z,40);o[5]=st[0];o[6]=st[1];o[7]=r;o[8]=v;o[9]=w[5*a+3];o[10]=w[5*(1-a)+3];}}
 return n;}
