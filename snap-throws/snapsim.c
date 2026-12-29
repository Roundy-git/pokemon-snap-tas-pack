#include <math.h>
#include <stdint.h>
#include <string.h>
#include <stdlib.h>
static unsigned char*R; 
static uint32_t W(uint32_t a){unsigned char*p=R+(a&0x3fffff);return p[0]<<24|p[1]<<16|p[2]<<8|p[3];}
static float F(uint32_t a){uint32_t w=W(a);float f;memcpy(&f,&w,4);return f;}
void setram(unsigned char*r){R=r;}
static float spd(float x,float*c){float v=c[0]*(x*x*x*x)+c[1]*(x*x*x)+c[2]*(x*x)+c[3]*x+c[4]; if(v<0.0f&&v>-0.001f)v=0;return sqrtf(v);}
static float integ(float s,float e,float*c){float st=(e-s)/8,sum=0,x;int i;for(x=s+st,i=2;i<9;i++,x+=st){if(i%2==0)sum+=4.0f*spd(x,c);else sum+=2.0f*spd(x,c);}return (spd(s,c)+sum+spd(e,c))*st/3;}
/* InterpData: s16? type,numPoints(+2), f32 unk04, points +8, duration +c, paramPoints +10, speedFunc +14 */
int ERR; int SEG; 
float uni(uint32_t d,float p,int fix){int type=W(d)>>24,n=(W(d)&0xffff);uint32_t pp=W(d+0x10),sf=W(d+0x14);float dur=F(d+0xc);int s=0;float low=0,high=1,mid,ct,ct2,tt; float c[5];int lv=0;
 if(p==1.0f)return 1.0f; while(F(pp+4*(s+1))<p)s++; SEG=s; ERR=0;
 if(type==0){mid=(p-F(pp+4*s))/(F(pp+4*s+4)-F(pp+4*s));return (s+mid)/(n-1.0f);}
 for(int i=0;i<5;i++)c[i]=F(sf+20*s+4*i);
 tt=(p-F(pp+4*s))*dur;
 while(1){int up=0;lv++;mid=(low+high)*0.5f;ct2=ct=integ(low,mid,c);if(tt<ct+0.00001f)high=mid;else{low=mid;ct2=ct;tt=tt-ct;up=1;}
  if(fabsf(low-high)<0.00001f)break; if(!(tt>ct2+0.00001f||tt<ct2-0.00001f)){ if(up){ERR=lv; if(fix&&high-low>1e-4) continue;} break;}}
 return (s+mid)/(n-1.0f);}
void evalp(uint32_t d,float p,int fix,float*o){float t=uni(d,p,fix);int type=W(d)>>24,n=(W(d)&0xffff);uint32_t pt=W(d+8);int s;float w0,w1,w2,w3;
 if(t<1.0f){t*=(float)(n-1);s=(short)t;t-=s;}else{s=n-2;t=1.0f;}
 int b=s; if(type==3){float a=F(d+4),t2=t*t,t3=t2*t;w0=(2*t2-t3-t)*a;w1=(2-a)*t3+(a-3)*t2+1;w2=(a-2)*t3+(3-2*a)*t2+a*t;w3=(t3-t2)*a;}
 else if(type==2){float q=1-t,t2=t*t,t3=t2*t;w0=q*q*q/6;w1=(3*t3-6*t2+4)/6;w2=(3*(t2-t3+t)+1)/6;w3=t3/6;}
 else if(type==1){b=s*3;float q=1-t;w0=q*q*q;w1=3*t*q*q;w2=3*t*t*q;w3=t*t*t;}
 else {w0=1-t;w1=t;w2=w3=0;}
 for(int i=0;i<3;i++)o[i]=F(pt+12*b+4*i)*w0+F(pt+12*b+12+4*i)*w1+F(pt+12*b+24+4*i)*w2+F(pt+12*b+36+4*i)*w3;}
typedef struct{int rx;float sx,yaw,cd,tsm,m,spd,mul,s8,cp; float at,t[2],ini[2],rate[2]; float dur; uint32_t D[2]; float sc[2],sn[2];}S;
static inline void st1(S*q,int x){float s=q->sx;
 if(fabsf(s)>.0005){q->rx+=(int)(5.0f*s);if(q->rx>60)q->rx=60;if(q->rx<-60)q->rx=-60;}else if(q->rx>50)q->rx-=3;else if(q->rx<-50)q->rx+=3;
 q->m=q->spd+q->m;{float c=q->cp,a=(q->sc[1]-q->sc[0])*c+q->sc[0],b=(q->sn[1]-q->sn[0])*c+q->sn[0];q->spd=q->mul*(a+(b-a)*q->m);} /* section speed factors */
 float sp=q->dur*q->m-q->at;q->at=q->at+sp;q->t[0]+=sp;q->t[1]+=sp;
 q->cp=q->cp+q->s8*0.005f;if(q->cp>1)q->cp=1;if(q->cp<0)q->cp=0;q->mul=q->tsm;
 s=(x>=6||x<=-6)?(float)(x/80.0):0;q->sx=s;if(q->rx>50||q->rx<-50)q->yaw=(float)((double)q->yaw+s*0.03*0.8);
 float a=q->cd+q->yaw;q->s8=(float)sin(a);q->tsm=(1.0f*0.0005f)*(1.0f+(float)cos(a)*0.25f);}
static int hit(S*q,int j,int*lv){float p=q->ini[j]+q->t[j]*q->rate[j];uni(q->D[j],p,0);*lv=ERR;return SEG;}
/* run a script, write m,cp,yaw,rx,err0,err1 for each step */
void runs(S*q0,int*xs,int n,double*o){S q=*q0;for(int i=0;i<n;i++){st1(&q,xs[i]);int a,b;hit(&q,0,&a);hit(&q,1,&b);double*r=o+8*i;r[0]=q.m;r[1]=q.cp;r[2]=q.yaw;r[3]=q.rx;r[4]=a;r[5]=b;r[6]=q.ini[0]+q.t[0]*q.rate[0];r[7]=q.t[1];}}
/* random small-stick scripts of up to 5 segments; hit level lv on line j within |m-ms|<tol, final yaw near yt. returns count, best scripts */
int srch(S*q0,int seed,long iters,int j,int lv,double ms,double tol,double yt,double ytol,int minA,int maxout,int*out,double*oy,int side){srand48(seed);int cnt=0;
 for(long it=0;it<iters&&cnt<maxout;it++){int xs[200];int n=0,k;for(k=0;k<6&&n<150;k++){int v=6+(int)(drand48()*10);if(drand48()<.5)v=-v;int L=k==5?150:1+(int)(drand48()*22);while(L--&&n<150)xs[n++]=v;}
  S q=*q0;int ok=0;for(int i=0;i<150;i++){st1(&q,xs[i]);if(abs(q.rx)<=50&&side)break;if(q.m>ms+tol)break;if(q.m>ms-tol){int l;hit(&q,j,&l);if(l==lv){ok=i+1;break;}}}
  if(!ok||ok<minA)continue;S r=q;st1(&r,xs[ok]);if(fabs(r.yaw-yt)>ytol)continue;
  out[cnt*201]=ok;for(int i=0;i<150;i++)out[cnt*201+1+i]=xs[i];oy[cnt]=r.yaw;cnt++;}
 return cnt;}
/* swing scripts: push the view outward, wait, come back slowly to view g=yaw+K*rx, then hold. finds ones that hit the spot */
int srch2(S*q0,int seed,long iters,int j,int lv,double ms,double tol,double gt,double gtol,double K,int maxout,int*out,double*oy){srand48(seed);int cnt=0;int sd0=q0->rx>=0?1:-1;
 for(long it=0;it<iters&&cnt<maxout;it++){int xs[260];int n=0;int sd=sd0;int v1=sd*(6+(int)(drand48()*60)),L1=2+(int)(drand48()*22),d0=(int)(drand48()*25),v2=6+(int)(drand48()*10),L2=(int)(drand48()*30),v3=6+(int)(drand48()*10);if(drand48()<.5)v2=-v2;int ph=drand48()<.5;int h=6+(int)(drand48()*3);
  S q=*q0;int ok=0;int stg=0;int hc=0;
  for(int i=0;i<250;i++){int x;double g=q.yaw+K*q.rx;
   if(i<d0)x=(i+ph)&1?h:-h;else if(i<d0+L1)x=v1;else if(i<d0+L1+L2)x=v2;else{double e=gt-g;if(fabs(e)>.0045&&!stg)x=e>0?v3:-v3;else{stg=1;if(fabs(e)>.0022)x=e>0?6:-6;else{x=(hc+++ph)&1?h:-h;}}}
   xs[i]=x;st1(&q,x);if(q.m>ms+tol)break;if(q.m>ms-tol){int l;hit(&q,j,&l);if(l==lv){ok=i+1;xs[i+1]=x>0?-6:6;break;}}}
  if(!ok)continue;double g=q.yaw+K*q.rx;if(fabs(g-gt)>gtol)continue;
  out[cnt*261]=ok;for(int i=0;i<=ok;i++)out[cnt*261+1+i]=xs[i];oy[cnt]=g;cnt++;}
 return cnt;}
static double G(S*q){return q->yaw+atan(.00439*q->rx);}
/* general scripts from any view: push, second push, settle on view gt, hold */
int srch3(S*q0,int seed,long iters,int j,int lv,double ms,double tol,double gt,double gtol,int maxout,int*out,double*oy){srand48(seed);int cnt=0;
 for(long it=0;it<iters&&cnt<maxout;it++){int xs[260];double g0=G(q0);int dir=(gt>g0?1:-1);if(drand48()<.25)dir=-dir;int d0=(int)(drand48()*drand48()*30);
  int v1=dir*(16+(int)(drand48()*64)),L1=2+(int)(drand48()*24),v2=(int)(drand48()*120)-60,L2=(int)(drand48()*14),v3=16+(int)(drand48()*50),v4=6+(int)(drand48()*10),h=6+(int)(drand48()*4),ph=drand48()<.5;S q=*q0;int ok=0,hc=0,st=0;
  for(int i=0;i<250;i++){int x;double e=gt-G(&q);
   if(i<d0)x=0;else if(i<d0+L1)x=v1;else if(i<d0+L1+L2)x=v2;else{double a=fabs(e);if(a>.05&&!st)x=e>0?v3:-v3;else if(a>.006){st=1;if(abs(q.rx)<=50)x=e>0?16:-16;else x=e>0?v4:-v4;}else{st=1;if(abs(q.rx)>50)x=(hc+++ph)&1?h:-h;else x=0;}}
   if(i>0&&abs(x-xs[i-1])>45)x=xs[i-1]+(x>xs[i-1]?45:-45);
   xs[i]=x;st1(&q,x);if(q.m>ms+tol)break;if(q.m>ms-tol){int l;hit(&q,j,&l);if(l==lv){ok=i+1;xs[i+1]=abs(q.rx)>50?(x>0?-6:6):0;break;}}}
  if(!ok)continue;double g=G(&q);if(fabs(g-gt)>gtol)continue;
  out[cnt*261]=ok;for(int i=0;i<=ok;i++)out[cnt*261+1+i]=xs[i];oy[cnt]=g;cnt++;}
 return cnt;}
