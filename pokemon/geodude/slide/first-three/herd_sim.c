// glide / shepherd simulator: one geodude, up to 3 sandshrews that walk to apples
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
static unsigned char R[0x800000]; static unsigned W(unsigned a){unsigned char*p=R+(a&0x7fffff);return p[0]<<24|p[1]<<16|p[2]<<8|p[3];}
static float F(unsigned a){unsigned v=W(a);float f;memcpy(&f,&v,4);return f;}
typedef struct{double h,ny;int s;}Gr;
static Gr gnd(double X,double Z){double x=X/100,z=Z/100+40;unsigned n=0x80302284,p=0;Gr g={-4000,1,-1};
 for(;;){int s=F(n)*x+F(n+4)*z+F(n+8)<=0;p=W(s?n+0x18:n+0x14);unsigned c=W(s?n+0x10:n+0xC);if(p)break;if(!c)return g;n=c;}
 double A=F(p),B=F(p+4),C=F(p+8),D=F(p+12),m=sqrt(A*A+B*B+C*C);g.h=C?-(A*x+B*z+D)/C*100:0;g.ny=C/m;g.s=W(p+16)>>8;return g;}
static int fb(int s){switch(s){case -1:case 0x7F66:case 0xFF00:case 0x337FB2:case 0x4CCCCC:case 0x7F6633:case 0x7F667F:case 0xFF0000:case 0xFF4C19:case 0xFF7FB2:return 1;}return 0;}
typedef struct{double x,y,z,r,o;}Pk;
static int walk(Pk*p,double vx,double vz){Gr g=gnd(p->x+vx,p->z+vz);if(fb(g.s))return 1;double l=hypot(vx,vz);if(l<1e-9)return 0;Gr q=gnd(p->x+vx/l*p->r,p->z+vz/l*p->r);if(fb(q.s))return 1;p->x+=vx;p->z+=vz;p->y=g.h;return 0;}
static const double GW[3][4]={{895.7,296.9,1823,1.3210},{1845.1,305.6,1374.2,.7485},{3002,258,720,.6246}},HM[3][2]={{663,1764},{1698,1215},{2885,558}};
typedef struct{int n;double s[3][2];int na[3];double a[3][9][3];}Pl; // start, apples: time,x,z
static void push(Pk*a,Pk*b,int ga){double dx=b->x-a->x,dy=b->y+b->o-a->y-a->o,dz=b->z-a->z,d=sqrt(dx*dx+dy*dy+dz*dz)-a->r-b->r;if(d>=0)return;double f=-d/2,l=hypot(dx,dz);if(l<1e-6)return;dx/=l;dz/=l;walk(a,-dx*f,-dz*f);walk(b,dx*f,dz*f);}
// obj: returns best score, fills out
static double tx,tz;static int iph=0,ic=0,mint=0,gap=80,eat=0,ion=0;static double igx,igz,isx,isz,iax,iaz;
static double run(int k,const Pl*P,int T,double*o,int pr){Pk g={GW[k][0],GW[k][1],GW[k][2],90,84.5},s[3];double go=GW[k][3]+M_PI,vx=sin(go)*6.6,vz=cos(go)*6.6,vy=6.6;int ph=0,c=0,ia[3]={0},on[3]={0},et[3]={0};double best=1e9;
 for(int i=0;i<P->n;i++){s[i].x=P->s[i][0];s[i].z=P->s[i][1];s[i].r=68;s[i].o=55;s[i].y=gnd(s[i].x,s[i].z).h;}
 if(iph){ph=iph;c=ic;g.x=igx;g.z=igz;g.y=gnd(igx,igz).h;}et[0]=eat;double cax=iax,caz=iaz;int cur=ion;if(cur)on[0]=1;
 for(int t=0;t<T;t++){
  if(ph==0){Gr q=gnd(g.x,g.z);if(g.y<q.h&&q.ny>.5){g.y=q.h;ph=1;c=0;}else{if(g.y<q.h){double n=0;(void)n;}vy-=.6;g.x+=vx;g.y+=vy;g.z+=vz;}}
  else if(ph==1){if(++c>=94)ph=2;}
  else if(ph==2){double dx=HM[k][0]-g.x,dz=HM[k][1]-g.z,l=hypot(dx,dz);if(l<3)ph=3;else if(walk(&g,dx/l*.66,dz/l*.66))ph=3;}
  if(ph==3)break;
  {if(ia[0]<P->na[0]&&t>=P->a[0][ia[0]][0]){const double*q=P->a[0][ia[0]];double D=hypot(q[1]-s[0].x,q[2]-s[0].z);int ok=D<600;if(on[0]){if(D>=hypot(cax-s[0].x,caz-s[0].z))ok=0;}else if(t<et[0])ok=0;ia[0]++;if(ok){on[0]=1;cax=q[1];caz=q[2];}}
   if(on[0]){double dx=cax-s[0].x,dz=caz-s[0].z,l=hypot(dx,dz);if(l<51){on[0]=0;et[0]=t+150;}else if(walk(&s[0],dx/l*2.64,dz/l*2.64)){on[0]=0;et[0]=t+60;}}}
  for(int i=0;i<P->n;i++)push(&g,&s[i],1);
  for(int i=0;i<P->n;i++)for(int j=i+1;j<P->n;j++)push(&s[i],&s[j],0);
  double d=hypot(g.x-tx,g.z-tz);if(d<best&&(ph>0||t>60)){best=d;o[0]=t;o[1]=g.x;o[2]=g.z;o[3]=ph;}
  if(pr&&t%pr==0){printf("%d ph%d g %.0f %.0f |",t,ph,g.x,g.z);for(int i=0;i<P->n;i++)printf(" %.0f %.0f%s",s[i].x,s[i].z,on[i]?"*":"");puts("");}
 }return best;}
static double U(){return rand()/(RAND_MAX+1.0);}static double N(){return sqrt(-2*log(1-U()))*cos(6.28318*U());}
static void rndspot(double*o){do{o[0]=-300+3200*U();o[1]=-300+2100*U();}while(fb(gnd(o[0],o[1]).s));}

static void fix(Pl*p){p->n=1;p->s[0][0]=isx;p->s[0][1]=isz;double m=mint;for(int q=0;q<9;q++){if(p->a[0][q][0]<m)p->a[0][q][0]=m;m=p->a[0][q][0]+gap;}}
int main(int c,char**v){FILE*f=fopen("/tmp/w/c/ram.bin","rb");fread(R,1,sizeof R,f);
 // k tx tz T na secs seed iph ic gx gz sx sz eat on ax az mint pr
 int k=atoi(v[1]);tx=atof(v[2]);tz=atof(v[3]);int T=atoi(v[4]),na=atoi(v[5]);double secs=atof(v[6]);srand(atoi(v[7]));iph=atoi(v[8]);ic=atoi(v[9]);igx=atof(v[10]);igz=atof(v[11]);isx=atof(v[12]);isz=atof(v[13]);eat=atoi(v[14]);ion=atoi(v[15]);iax=atof(v[16]);iaz=atof(v[17]);mint=atoi(v[18]);int pr=atoi(v[19]);
 clock_t t0=clock();double gb=1e9,o[4];Pl GB;memset(&GB,0,sizeof GB);
 while((clock()-t0)/(double)CLOCKS_PER_SEC<secs){Pl b;double bs=1e9;memset(&b,0,sizeof b);
  for(int i=0;i<100;i++){Pl p;memset(&p,0,sizeof p);p.na[0]=1+rand()%na;double t=mint;for(int q=0;q<9;q++){t+=U()*T/6;p.a[0][q][0]=t;double A=6.2832*U(),D=100+480*U();double*z=q?p.a[0][q-1]+1:&isx;double zx=q?z[0]:isx,zz=q?z[1]:isz;p.a[0][q][1]=zx+D*sin(A);p.a[0][q][2]=zz+D*cos(A);}fix(&p);double s=run(k,&p,T,o,0);if(s<bs){bs=s;b=p;}}
  for(int i=0,st=0;st<500&&i<4000;i++,st++){Pl p=b;double w=pow(10,-2*U());int m=1+rand()%3;while(m--){int q=rand()%p.na[0];switch(rand()%3){case 0:p.a[0][q][1]+=300*w*N();p.a[0][q][2]+=300*w*N();break;case 1:p.a[0][q][0]+=150*w*N();break;case 2:if(U()<.3)p.na[0]=1+rand()%na;}}fix(&p);double s=run(k,&p,T,o,0);if(s<bs-1e-9){bs=s;b=p;st=0;}}
  if(bs<gb){gb=bs;GB=b;}if(gb<3)break;}
 run(k,&GB,T,o,0);printf("%.0f at %.0f (%.0f,%.0f)",gb,o[0],o[1],o[2]);for(int q=0;q<GB.na[0];q++)printf(" [%.0f %.0f,%.0f]",GB.a[0][q][0],GB.a[0][q][1],GB.a[0][q][2]);puts("");if(pr)run(k,&GB,(int)o[0]+1,o,pr);}
