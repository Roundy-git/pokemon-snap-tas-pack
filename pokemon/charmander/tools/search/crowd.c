#include "sim.c"
typedef struct{double x,y,z,yaw;int st;double at;int tgt,app;int hit;int tm;} CH; // st:0 idle 1 run 2 jump 3 shake 4 wander/other(frozen) 5 roar(summon)
typedef struct{int on,fly,bn;double p[3],v[3],pr[3];double rest;int hitany;} AP;
#define NA 40
typedef struct{CH c[6];int n;AP a[NA];int na;int T;} SM;
int smsize(){return sizeof(SM);}
static int typ(double x,double z){int t;ground(x,z,0,&t);return t&0xffffff;}
static int forb(double x,double z){int t=typ(x,z);switch(t){case 0x007F66:case 0x00FF00:case 0x337FB2:case 0x4CCCCC:case 0x7F6633:case 0x7F667F:case 0xFF0000:case 0xFF4C19:case 0xFF7FB2:return 1;}return 0;}
static int stepw(CH*c,double vx,double vz){if(forb(c->x+vx,c->z+vz))return 1;double l=sqrt(vx*vx+vz*vz);if(l<1e-9)return 0;if(forb(c->x+vx/l*54,c->z+vz/l*54))return 1;c->x+=vx;c->z+=vz;c->y=ground(c->x,c->z,0,0);return 0;}
static double wrp(double a){while(a<0)a+=2*M_PI;while(a>=2*M_PI)a-=2*M_PI;return a;}
static void turn(CH*c,double t,double s){double y=wrp(c->yaw),d=wrp(t)-y;if(fabs(d)>s){double g=fabs(d)<M_PI?(d>0?1:-1):(d>0?-1:1);c->yaw=y+g*s;}else c->yaw=wrp(t);}
static void coll(CH*c,double*q){q[0]=c->x-15*sin(c->yaw);q[1]=c->y+112;q[2]=c->z-15*cos(c->yaw);}
static void notify(SM*s,int a){AP*p=&s->a[a];for(int i=0;i<s->n;i++){CH*c=&s->c[i];if(c->st==3||c->st==5||c->st==6)continue;double d=sqrt(pow(c->x-p->p[0],2)+pow(c->y-p->p[1],2)+pow(c->z-p->p[2],2));if(d<600){c->app=a;c->tgt=a;c->st=1;c->at=0;c->tm=0;}}}
static void apstep(SM*s,int k){AP*a=&s->a[k];double*p=a->p,*v=a->v;int ty;double N[3],h=ground(p[0],p[2],N,&ty);ty&=0xffffff;double d=p[1]-h;
 if(d<=.375){if(d<-.375){double A_[3],b[3];memcpy(A_,a->pr,24);memcpy(b,p,24);memcpy(a->pr,p,24);int i=16;while(i--){for(int q=0;q<3;q++)p[q]=(A_[q]+b[q])*.5;h=ground(p[0],p[2],N,&ty);if(fabs(p[1]-h)<=.375){p[1]=h;break;}if(p[1]<h)memcpy(b,p,24);else memcpy(A_,p,24);}if(i<0)p[1]=h;ty&=0xffffff;}else memcpy(a->pr,p,24);
  double sp=sqrt(v[0]*v[0]+v[1]*v[1]+v[2]*v[2]),u[3]={v[0]/sp,v[1]/sp,v[2]/sp};double m=mu(ty);p[1]=h+12;if(m==0){p[1]=h;a->fly=2;a->rest=0;return;}sp*=m;if(sp<13&&N[1]<.866)sp=13;
  if(sp<13){a->fly=0;a->rest=0;}else{double q=2*(u[0]*N[0]+u[1]*N[1]+u[2]*N[2]);for(int j=0;j<3;j++){v[j]=(u[j]-q*N[j])*sp;p[j]+=v[j]*.5;}}
  notify(s,k);a->bn++;return;}
 memcpy(a->pr,p,24);double vl=sqrt(v[0]*v[0]+v[1]*v[1]+v[2]*v[2]),sp=vl*.5,bf=sp;int bi=-1;double bc[3];
 for(int i=0;i<s->n;i++){double q[3],e[3],D=0,f=0;coll(&s->c[i],q);for(int j=0;j<3;j++){e[j]=q[j]-p[j];D+=e[j]*e[j];f+=e[j]*v[j]/vl;}if(f>0){double w=54.*54-D+f*f;if(w<0)continue;double g=f-sqrt(w);if(g<bf){bf=g;bi=i;memcpy(bc,q,24);}}}
 if(bi>=0){double q[3],nn[3],l=0,u[3]={v[0]/vl,v[1]/vl,v[2]/vl};for(int j=0;j<3;j++){q[j]=p[j]+bf*u[j];nn[j]=q[j]-bc[j];l+=nn[j]*nn[j];}l=sqrt(l);double dt=0;for(int j=0;j<3;j++){nn[j]/=l;dt+=u[j]*nn[j];}double w[3];l=0;for(int j=0;j<3;j++){w[j]=(u[j]-2*dt*nn[j])*sp*.5-(j==1?.6:0);l+=w[j]*w[j];}if(sqrt(l)<10)for(int j=0;j<3;j++)w[j]=nn[j]*10;for(int j=0;j<3;j++){v[j]=w[j];p[j]=q[j]+w[j]*.5;}
  CH*c=&s->c[bi];a->hitany++;if(c->st!=3){c->st=3;c->at=0;c->app=-1;}return;}
 v[1]-=.6;for(int j=0;j<3;j++)p[j]+=v[j]*.5;if(p[1]<-900)a->on=0;}
static void p2(AP*a){a->p[1]-=2;a->rest+=1;if(a->rest>57)a->on=0;}
int add(SM*s,const double*p,const double*v){for(int k=0;k<NA;k++)if(!s->a[k].on){int used=0;for(int i=0;i<s->n;i++)if(s->c[i].app==k||s->c[i].tgt==k)used=1;if(used)continue;AP*a=&s->a[k];memset(a,0,sizeof*a);a->on=a->fly=1;memcpy(a->p,p,24);memcpy(a->v,v,24);memcpy(a->pr,p,24);if(k>=s->na)s->na=k+1;return k;}return -1;}
static void search(SM*s,CH*c){double bd=600;int b=-1;double cd=1e9;for(int k=0;k<s->na;k++)if(s->a[k].on){double*p=s->a[k].p,d=sqrt(pow(c->x-p[0],2)+pow(c->y-p[1],2)+pow(c->z-p[2],2));if(d<cd){cd=d;b=k;}}if(b>=0&&cd<bd&&s->a[b].fly!=1&&b!=c->app){c->app=b;c->tgt=b;c->st=1;c->at=0;}}
void run(SM*s,int n){while(n--){s->T++;
 for(int i=0;i<s->n;i++){CH*c=&s->c[i];AP*a=c->tgt>=0?&s->a[c->tgt]:0;c->tm++;
  if(c->st==0||c->st==4){c->at+=c->st==0?.5:0;if(c->st==0&&c->at>=60)c->at-=60;search(s,c);continue;}
  if(c->st==1){if(!a||!a->on){c->st=0;c->at=0;continue;}c->at+=1;if(c->at>=32)c->at-=32;double dx=a->p[0]-c->x,dz=a->p[2]-c->z,l=sqrt(dx*dx+dz*dz),hs=80*.033;if(stepw(c,dx/l*hs,dz/l*hs)){c->st=0;c->at=0;continue;}turn(c,atan2(dx,dz),.1);double d=sqrt(pow(c->x-a->p[0],2)+pow(c->y-a->p[1],2)+pow(c->z-a->p[2],2));if(d<40+hs){c->st=2;c->at=0;}continue;}
  if(c->st==2){c->at+=1;if(a&&a->on)turn(c,atan2(a->p[0]-c->x,a->p[2]-c->z),.1);if(c->at>=100){if(a&&a->on)c->at-=100;else{c->st=0;c->at=0;}}continue;}
  if(c->st==3){c->at+=.5;if(c->at>=30){c->st=0;c->at=0;}continue;}
  if(c->st==5){c->at+=.5;continue;}}
 for(int k=0;k<s->na;k++){AP*a=&s->a[k];if(!a->on)continue;if(a->fly==1)apstep(s,k);else if(a->fly==2){p2(a);}else{a->rest+=.5;if(a->rest>170)a->on=0;}}
 double q[6][3];for(int i=0;i<s->n;i++)coll(&s->c[i],q[i]);
 for(int i=0;i<s->n;i++)for(int j=i+1;j<s->n;j++){double*A_=q[i],*B=q[j];double f=sqrt(pow(A_[0]-B[0],2)+pow(A_[1]-B[1],2)+pow(A_[2]-B[2],2))-108;if(f<0){f=-f/2;double dx=A_[0]-B[0],dz=A_[2]-B[2],l=sqrt(dx*dx+dz*dz)+1e-9;double ux=dx/l*f,uz=dz/l*f;stepw(&s->c[i],ux,uz);coll(&s->c[i],q[i]);dx=q[j][0]-q[i][0]*0-A_[0]*1;dx=B[0]-A_[0];dz=B[2]-A_[2];l=sqrt(dx*dx+dz*dz)+1e-9;stepw(&s->c[j],dx/l*f,dz/l*f);coll(&s->c[j],q[j]);}}
}}

#define QW 75
#define QH 48
// eye table: per step from T0: x,y,z ; vel dir from yaw,pit
static double EY[4096][3];static int ET0,EN;void seteye(const double*e,int n,int T0){memcpy(EY,e,24*n);EN=n;ET0=T0;}
static double KW=46,KH=74,KC=66,KA=1;void setell(double a,double b,double c,double d){KW=a;KH=b;KC=c;KA=d;}
double quick(const SM*s,const double*E,int jm){int n=s->n,o[6];double d[6],px[6],py[6],rw[6],rh[6];double cx=0,cz=0,cy=0,W=0;for(int i=0;i<n;i++){const CH*c=&s->c[i];double dx=c->x-E[0],dz=c->z-E[2],l2=dx*dx+dz*dz,w=1/l2;cx+=w*dx;cz+=w*dz;cy+=w*(c->y+70-E[1]);W+=w;}cx/=W;cz/=W;cy/=W;double l=hypot(cx,cz),s0=cx/l,c0=cz/l,L=sqrt(l*l+cy*cy),cp=l/L,sp=cy/L;const double f=89.5669/3;
 static __thread signed char id[QH][QW];static __thread short I[6][QH+1][QW+1];memset(id,-1,sizeof id);
 for(int i=0;i<n;i++){const CH*c=&s->c[i];double x=c->x-E[0],y=c->y+KC-E[1],z=c->z-E[2];double h=x*s0+z*c0,q=h*cp+y*sp;d[i]=q;if(q<30)q=30;px[i]=QW/2.+f*(-x*c0+z*s0)/q;py[i]=QH/2.-f*(y*cp-h*sp)/q;rw[i]=f*KW/q;rh[i]=f*KH/q;o[i]=i;}
 for(int i=1;i<n;i++)for(int j=i;j&&d[o[j]]>d[o[j-1]];j--){int t=o[j];o[j]=o[j-1];o[j-1]=t;}
 for(int k=0;k<n;k++){int i=o[k];if(d[i]<60)continue;int y0=ceil(py[i]-rh[i]),y1=floor(py[i]+rh[i]);if(y0<0)y0=0;if(y1>QH-1)y1=QH-1;for(int y=y0;y<=y1;y++){double u=(y-py[i])/rh[i],w=rw[i]*sqrt(1-u*u);int a=ceil(px[i]-w),b=floor(px[i]+w);if(a<0)a=0;if(b>QW-1)b=QW-1;for(int x=a;x<=b;x++)id[y][x]=i;}}
 for(int i=0;i<n;i++)for(int y=0;y<QH;y++){int q=0;I[i][0][0]=0;if(!y)memset(I[i][0],0,sizeof I[i][0]);I[i][y+1][0]=0;for(int x=0;x<QW;x++){q+=id[y][x]==i;I[i][y+1][x+1]=I[i][y][x+1]+q;}}
 double B=0;double ar[6];for(int i=0;i<n;i++)ar[i]=M_PI*rw[i]*rh[i]*9;
 for(int y=0;y<=QH-16;y+=1)for(int x=0;x<=QW-21;x+=1){double sm=0,v[6],vm[6];for(int i=0;i<n;i++){int k=I[i][y+16][x+21]-I[i][y][x+21]-I[i][y+16][x]+I[i][y][x];double p=k*9.;v[i]=vm[i]=0;if(p<4)continue;vm[i]=fmin(1,p/ar[i]);v[i]=(.2+.8*fmin(p*KA,768)/768)*vm[i]*1000;sm+=v[i];}
  for(int i=0;i<n;i++)if((jm>>i&1)&&vm[i]>.62&&id[y+8][x+10]==i&&sm+v[i]+2400>B)B=sm+v[i]+2400;}
 return B;}
static void vdir(const double*E,double yaw,double pit,const double*cv,double*v){double d[3]={1270*cos(pit)*sin(yaw),1270*sin(pit)+100,1270*cos(pit)*cos(yaw)},n=sqrt(d[0]*d[0]+d[1]*d[1]+d[2]*d[2]);for(int j=0;j<3;j++)v[j]=50*d[j]/n+cv[j];}
// A: k*3 (T,yaw,pit). photo T range. returns best quick score; bt[] top times
double plan(const SM*s0,const double*A,int k,int gap,int tmin,int tmax,int step,int*bt,double*bv){SM s=*s0;for(int i=0;i<k;i++){int T=A[3*i];if(T>s.T)run(&s,T-s.T);int e=T-ET0;if(e<0||e+4>=EN)return 0;double cv[3],v[3];for(int j=0;j<3;j++)cv[j]=(EY[e+4][j]-EY[e][j])/4;vdir(EY[e],A[3*i+1],A[3*i+2],cv,v);add(&s,EY[e],v);}
 run(&s,gap);if(s.T<tmin)run(&s,tmin-s.T);double B=0;*bt=0;while(s.T<=tmax&&s.T-ET0<EN){int jm=0;for(int i=0;i<s.n;i++)if(s.c[i].st==2)jm|=1<<i;if(jm){double q=quick(&s,EY[s.T-ET0],jm);if(q>B){B=q;*bt=s.T;}}run(&s,step);}*bv=B;return B;}
