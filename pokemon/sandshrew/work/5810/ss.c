#ifdef FASTC
#include "cartf.c"
#else
#include "cartx.c"
#endif
#include "offs.h"
/* Sandshrew crowd of Valley block 1. mons 0..2 = Geodude 1..3, 3 = S1, 4 = S3, 5 = S2 (object list order) */
/* yaw while underground and while popping out follows the cart */
enum{HID,EMG,IDLE,WALK,RUNC,APP,EAT,EATC,FALL,LIE,GETUP,HIT,GWALL,GFALL,GLAND,GIDLE,GHOME};
typedef struct{ float x,y,z,yaw,at; int an,st,ap,tg,endf,reached,ended,loops,path,turn; float ex,pd,vx,vy,vz,ty; int cmd,csrc,aux; float cx,cy,cz; } Vx;
#define NM 6
#define NI 8
typedef struct{ S c; Vx v[NM]; It it[NI]; int id[NI]; int step,nthrow,nrand,ev[8]; int shn; float shv; } W3;
int sizew(void){return sizeof(W3);} int sizev(void){return sizeof(Vx);}
/* 0 idle 1 walk 2 run 3 hit 4 fall 5 lie 6 getup 7 eat 8 emerge 9 dig | 10 wall 11 fall 12 land 13 idle 14 walk (Geodude) */
static const float ASP[15]={.5f,.4f,1.3f,.5f,.45f,.5f,.5f,1.0f,.5f,.5f,.7f,.5f,.5f,.5f,.7f}, ALN[15]={40,32,32,52,53,48,58,64,37,105,30,29,19,29,30};
static int badg(int t){ switch(t){case 0x007F66:case 0x00FF00:case 0x337FB2:case 0x4CCCCC:case 0x7F6633:case 0x7F667F:case 0xFF0000:case 0xFF4C19:case 0xFF7FB2:return 1;} return 0; }
#define RAD(i) ((i)<3?90.0f:68.0f)
static void off(Vx*v){ const float*o=OFFS[v->an][0]; int n=OFFN[v->an]; float t=v->at/ALN[v->an]*n; int k=(int)t; float f=t-k; if(k>=n){k=n;f=0;} float p[3]; for(int i=0;i<3;i++)p[i]=o[3*k+i]+(k<n?f*(o[3*k+3+i]-o[3*k+i]):0); float s=sinf(v->yaw),c=cosf(v->yaw); v->cx=v->x+p[0]*c+p[2]*s; v->cy=v->y+p[1]; v->cz=v->z-p[0]*s+p[2]*c; }
static int walk(const Course*C,int b,Vx*v,float dx,float dz,float r){ Gr g,h; ground(C,b,v->x+dx,v->z+dz,&g); if(badg(g.t))return 1; float l=sqrtf(dx*dx+dz*dz); if(l>0){ ground(C,b,v->x+dx/l*r,v->z+dz/l*r,&h); if(badg(h.t))return 1; } v->x+=dx; v->z+=dz; v->y=g.h; return 0; }
static float wr2(float a){ a-=(int)(a/TAU)*TAU; if(a<0)a+=TAU; return a; }
static int turn(Vx*v,float t,float sp){ float y=wr2(v->yaw),d=t-y; if(fabsf(d)>sp){ float s=d>0?1:-1; if(fabsf(d)>=PI)s=-s; v->yaw=y+s*sp; return 0; } v->yaw=t; return 1; }
static void anim(Vx*v,int a){ if(v->an!=a){ v->an=a; v->at=0; } else v->at+=ASP[a]; v->loops=0; v->endf=0; }
static int apple(W3*w,int id){ for(int i=0;i<NI;i++)if(w->id[i]==id&&w->it[i].state>0)return i; return -1; }
static float d3(float x,float y,float z){ return sqrtf(x*x+y*y+z*z); }
static void go(W3*w,Vx*v,int s){ v->st=s; v->endf=0; if(s!=GLAND)v->reached=v->ended=0;
  switch(s){ case EMG:anim(v,8);v->path=0;break; case IDLE:v->path=0;anim(v,0);break; case APP:anim(v,1);v->path=1;v->turn=0;break; case EAT:anim(v,7);v->path=2;v->turn=0;break; case EATC:v->path=0;break;
    case FALL:v->path=0;anim(v,4);break; case LIE:anim(v,5);break; case GETUP:anim(v,6);break; case HIT:v->path=0;anim(v,3);break;
    case GFALL:{ v->ty=v->yaw+PI; v->ty-=(int)(v->ty/TAU)*TAU; Vx q_=*v; turn(&q_,v->ty,PI/45); float y=q_.yaw+PI; if(y<0)y+=TAU; else if(y>TAU)y-=(int)(y/TAU)*TAU; float sp=(float)(200.0f*0.033); v->vx=sinf(y)*sp; v->vy=sp; v->vz=cosf(y)*sp; v->path=6; v->ty=v->yaw+PI; v->ty-=(int)(v->ty/TAU)*TAU; v->aux=1; anim(v,11); break; }
    case GLAND:anim(v,12);break; case GIDLE:v->path=0;anim(v,13);break; case GHOME:anim(v,14);v->path=0;break; } }
static int inter(const Course*C,W3*w,Vx*v){ if(v->st==IDLE||v->st==WALK||v->st==RUNC){ int b=-1; float bd=1e30f; for(int i=0;i<NI;i++)if(w->it[i].state>0){ It*t=&w->it[i]; float x=v->x-t->pos[0],y=v->y-t->pos[1],z=v->z-t->pos[2],d=x*x+y*y+z*z; if(d<bd){bd=d;b=i;} } if(b>=0&&w->id[b]!=v->ap&&w->it[b].kind==0xA3&&w->it[b].state==2&&sqrtf(bd)<600.0f){ v->ap=v->tg=w->id[b]; go(w,v,APP); return 1; } } return 0; }
static void state(const Course*C,W3*w,Vx*v){ for(int k=0;k<6;k++){ if(inter(C,w,v))continue; int s=v->st; if(s==HID||s==GWALL||s==GHOME)return;
    if(s==APP){ if(v->ended){ go(w,v,v->reached?EAT:IDLE); continue; } return; }
    if(s==GFALL){ if(v->ended){ go(w,v,GLAND); continue; } return; }
    if(!v->endf)return; if(s==GLAND&&v->aux)return;
    int n=s==EMG||s==GETUP||s==HIT?IDLE:s==FALL?LIE:s==LIE?GETUP:s==EATC?(apple(w,v->tg)>=0?APP:IDLE):s==EAT?(apple(w,v->tg)>=0?EAT:-1):s==GLAND?GIDLE:s==GIDLE?GHOME:-1;
    if(n<0){ w->nrand++; go(w,v,IDLE); return; } go(w,v,n); } }
static float CP[3]; static int LANDED;
static float head(float dx,float dz,float*ox,float*oz,float len){ if(fabsf(dz)<0.00001f){dx=1;dz=0;} float i=len/sqrtf(dx*dx+dz*dz); dx*=i;dz*=i; if(ox){*ox=dx;*oz=dz;} float h=atan2f(dx,dz); if(h<0)h+=TAU; return h; }
static float hd3(float dx,float dz){ if(fabsf(dz)<0.00001f){dx=1;dz=0;} float h=atan2f(dx,dz); if(h<0)h+=TAU; return h; }
static void path_(const Course*C,W3*w,Vx*v){ int b=w->c.blk; const float H=(float)(80.0f*0.033);
  if(v->aux&&v->st==GFALL||v->aux&&v->st==GLAND){ if(turn(v,v->ty,PI/45))v->aux=0; }
  if(v->st==HID||v->st==EMG){ turn(v,hd3(CP[0]-v->x,CP[2]-v->z),0.1f); return; }
  if(!v->path||v->ended)return;
  if(v->path==6){ Gr g; ground(C,b,v->x,v->z,&g); if(v->y<g.h){ if(g.n[1]/sqrtf(g.n[0]*g.n[0]+g.n[1]*g.n[1]+g.n[2]*g.n[2])>0.5f){ v->y=g.h; v->ended=1; LANDED=(int)(v-w->v)+1; return; } float d[3]={v->vx,v->vy,v->vz},s=nrm(d); refl(d,g.n); v->vx=d[0]*s;v->vy=d[1]*s;v->vz=d[2]*s; } v->vy-=0.6f; v->x+=v->vx; v->y+=v->vy; v->z+=v->vz; return; }
  if(v->path==1){ int i=apple(w,v->tg); if(v->turn==0){ if(i>=0)v->ex=hd3(w->it[i].pos[0]-v->x,w->it[i].pos[2]-v->z); else {} v->turn=1; }
      if(v->turn==1){ if(i>=0||1){ if(!turn(v,v->ex,0.1f))return; } anim(v,2); v->turn=2; i=apple(w,v->tg); }
      if(i<0){ v->ended=1; return; } It*t=&w->it[i]; float dx,dz,h=head(t->pos[0]-v->x,t->pos[2]-v->z,&dx,&dz,H); if(walk(C,b,v,dx,dz,68.0f)){ v->ended=1; return; } turn(v,h,0.1f); float d=d3(t->pos[0]-v->x,t->pos[1]-v->y,t->pos[2]-v->z); if(fabsf(d-50.0f)<H||d<50.0f){ v->reached=1; v->ended=1; } return; }
  if(v->path==2){ int i=apple(w,v->tg); if(i<0)return; if(v->turn==0){ v->ex=hd3(w->it[i].pos[0]-v->x,w->it[i].pos[2]-v->z); v->turn=1; } if(turn(v,v->ex,0.1f))v->turn=0; return; } }
int wstep(const Course*C,W3*w,int cur,int ix,int iy){ R=C->ram; S*s=&w->c; int b0=s->blk; LANDED=0;
  w->shv=0; if(w->shn>0){ if(w->shn>=2)w->shv=15.0f*cosf(.3f*(w->shn-2)); if(++w->shn>60)w->shn=0; } SHK=w->shv; S nc=*s; int r=step(C,&nc,cur,ix,iy); for(int k=0;k<3;k++)CP[k]=nc.pos[k]-(C->b[b0].wp[k]-C->b[nc.blk].wp[k])*100.0f;
  for(int i=0;i<NM;i++){ Vx*v=&w->v[i]; if(v->loops>0)v->endf=1; if(v->cmd){ int c=v->cmd,s_=v->st; v->cmd=0; if(c==14){ int k=apple(w,v->csrc); if(k<0)continue; It*t=&w->it[k]; if(!(d3(v->x-t->pos[0],v->y-t->pos[1],v->z-t->pos[2])<600.0f))continue; }
        int f=s_==IDLE||s_==WALK||s_==RUNC;
        if(c==20){ if(s_==HID)go(w,v,EMG); }
        else if(c==9){ if(s_==GWALL)go(w,v,GFALL); else if(f||s_==GETUP||s_==HIT||s_==APP||s_==EAT||s_==EATC)go(w,v,FALL); }
        else if(c==13){ if(f||s_==GETUP||s_==HIT||s_==APP||s_==EAT||s_==EATC)go(w,v,HIT); }
        else if(c==14){ if(f||s_==APP){ v->ap=v->tg=v->csrc; go(w,v,APP); } else if(s_==EAT){ int l=v->loops,e=v->endf; v->ap=v->tg=v->csrc; go(w,v,EATC); v->endf=e; } } } }
  for(int i=3;i<NM;i++){ Vx*v=&w->v[i]; v->pd=d3(CP[0]-v->x,CP[1]-v->y,CP[2]-v->z); if(v->st!=HID&&v->pd<80.0f)w->nrand+=9; }
  for(int i=0;i<NM;i++)state(C,w,&w->v[i]);
  float sp[4*NM]; int sn=0,si[NM]; for(int i=0;i<NM;i++){ Vx*v=&w->v[i]; if(v->st==HID)continue; sp[4*sn]=v->cx; sp[4*sn+1]=v->cy; sp[4*sn+2]=v->cz; sp[4*sn+3]=RAD(i); si[sn++]=i; }
  for(int k=0;k<NI;k++){ It*t=&w->it[k]; if(t->state<=0)continue; int e=itstep(C,b0,t,sn,sp); if(e==1&&t->kind==0xA3){ for(int i=3;i<NM;i++){ Vx*v=&w->v[i]; if(v->st==HID||v->cmd==9||v->cmd==13)continue; float d=d3(v->x-t->pos[0],v->y-t->pos[1],v->z-t->pos[2]); if(d<700.0f){v->cmd=14;v->csrc=w->id[k];} } }
      else if(e>=4){ Vx*v=&w->v[si[e-4]]; v->cmd=t->kind==0xA2?9:13; v->csrc=w->id[k]; w->ev[0]=w->step; w->ev[1]=si[e-4]; w->ev[2]=t->kind; } }
  for(int i=0;i<NM;i++){ path_(C,w,&w->v[i]); if(LANDED){ Vx*g=&w->v[LANDED-1]; w->ev[3]=w->step; w->ev[4]=LANDED; w->shn=1; for(int j=3;j<NM;j++){ Vx*v=&w->v[j]; if(v->st==HID&&d3(v->x-g->x,v->y-g->y,v->z-g->z)<600.0f){v->cmd=20;} } LANDED=0; } }
  for(int i=0;i<NM;i++){ Vx*v=&w->v[i]; if(v->st==HID)continue; v->at+=ASP[v->an]; if(v->at>=ALN[v->an]){ v->at-=ALN[v->an]; v->loops++; } }
  for(int i=0;i<NM;i++)off(&w->v[i]);
  for(int i=0;i<NM;i++){ Vx*a=&w->v[i]; if(a->st==HID)continue; float ax=a->cx,ay=a->cy,az=a->cz; for(int j=i+1;j<NM;j++){ if(j<3)continue; Vx*b=&w->v[j]; if(b->st==HID)continue; float bx=b->cx,by=b->cy,bz=b->cz,d=d3(ax-bx,ay-by,az-bz)-(RAD(i)+RAD(j)); if(d<0){ d=-d; float dx,dz; head(ax-bx,az-bz,&dx,&dz,d/2); walk(C,b0,a,dx,dz,RAD(i)); off(a); head(bx-ax,bz-az,&dx,&dz,d/2); walk(C,b0,b,dx,dz,RAD(j)); off(b); } } }
  *s=nc; if(s->blk!=b0)w->nrand+=1000;
  if(r==0xA3||r==0xA2){ int k; for(k=0;k<NI&&w->it[k].state>0;k++); if(k==NI)k=0; itnew(s,r,&w->it[k]); itstep(C,s->blk,&w->it[k],0,0); w->id[k]=++w->nthrow; }
  w->step++; return r; }
int wrun(const Course*C,W3*w,int n,const int*in){ int r=0; for(int i=0;i<n;i++){ int q=wstep(C,w,in[3*i],in[3*i+1],in[3*i+2]); if(q)r=q; } return r; }
/* closest approach of a throw to a sphere for every crosshair spot; returns best (max depth) */
float reach(const Course*C,const S*s0,int kind,const float*c,float rad,int*br){ R=C->ram; S s=*s0; float best=1e9; for(int rx=-60;rx<=60;rx++)for(int ry=-90;ry<=20;ry++){ s.rx=rx;s.ry=ry; aim(&s); It t; for(int k=0;k<3;k++)s.te[k]=s.eye[k]; itnew(&s,kind,&t); for(int i=0;i<500&&t.state==1;i++){ itstep(C,s.blk,&t,0,0); float d=d3(t.pos[0]-c[0],t.pos[1]-c[1],t.pos[2]-c[2])-rad; if(d<best){best=d;br[0]=rx;br[1]=ry;br[2]=i;} if(kind==0xA2&&t.state!=1)break; } } return best; }
#include <time.h>
#include <stdio.h>
typedef struct{ int c,n,x,y,k,r,w; } Act;
static __thread unsigned long long rs=88172645463325252ULL; static double U(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return (rs>>11)*(1.0/9007199254740992.0); }
static double N01(void){ return sqrt(-2*log(U()+1e-300))*cos(6.283185307*U()); }
/* one action: wait w (w<0: |w| camera presses that hold the cart), C button c, stick for n, throw k (0 = no throw). r: hold R. Inputs are recorded when RECB is set */
static __thread int*RECB=0; static __thread int RECN=0;
static int ST(const Course*C,W3*w,int b,int x,int y){ if(RECB){ RECB[3*RECN]=b;RECB[3*RECN+1]=x;RECB[3*RECN+2]=y;RECN++; } return wstep(C,w,b,x,y); }
int doact(const Course*C,W3*w,const Act*a){ int h=a->r?0x10:0; if(a->w<0){ int q=w->c.di==3?2:w->c.di==1?1:w->c.di==0?2:1; for(int i=0;i<-a->w;i++){ ST(C,w,q,0,0); int g=0; do ST(C,w,0,0,0); while(w->c.turn&&g++<40); q=3-q; } } for(int i=0;i<a->w;i++)ST(C,w,h,0,0); if(a->c){ ST(C,w,h|a->c,0,0); int g=0; do ST(C,w,h,0,0); while(w->c.turn&&g++<40); } if(!a->k)return 1; int g=0; while(w->c.thr>a->n&&g++<60)ST(C,w,h,0,0); for(int i=0;i<a->n;i++)ST(C,w,h,a->x,a->y); g=0; while(w->c.thr>0&&g++<60)ST(C,w,h,a->x,a->y); int r=ST(C,w,h|a->k,a->x,a->y); ST(C,w,h,0,0); return r==0xA3||r==0xA2; }
int recact(const Course*C,W3*w,const Act*a,int n,int*out){ RECB=out;RECN=0; for(int i=0;i<n;i++)doact(C,w,a+i); RECB=0; return RECN; }
/* one throw search: choose stick (n,x,y) [and wait up to wmax, C presses in cset] so that a ball hits mon k (kind B) or an apple comes to rest near (tx,tz) */
float thr(const Course*C,const W3*w0,int kind,int mon,float tx,float tz,int wmin,int wmax,int cmask,int rr,double secs,unsigned long long seed,Act*best){ rs=seed*2654435761ULL+88172645463325252ULL; for(int i=0;i<20;i++)U(); struct timespec q; clock_gettime(CLOCK_MONOTONIC,&q); double t0=q.tv_sec+q.tv_nsec*1e-9; float bs=1e9; int cs[4],nc=0; for(int b=1;b<=4;b<<=1)if(cmask&b)cs[nc++]=b; if(cmask&8)cs[nc++]=0;
  for(int it=0;;it++){ if(!(it&15)){ clock_gettime(CLOCK_MONOTONIC,&q); if(q.tv_sec+q.tv_nsec*1e-9-t0>secs)break; } Act a; if(bs>1e8||U()<.25){ a.c=nc?cs[(int)(U()*nc)]:0; a.n=10+(int)(U()*45); a.x=(int)(U()*150)-75; a.y=(int)(U()*150)-75; a.w=wmin+(int)(U()*(wmax-wmin+1)); } else { a=*best; float s=U()<.5?3:12; a.x+=(int)lround(s*N01()); a.y+=(int)lround(s*N01()); a.n+=(int)lround(s/4*N01()); if(U()<.3)a.w+=(int)lround(s*N01()); if(a.x>78)a.x=78; if(a.x<-78)a.x=-78; if(a.y>78)a.y=78; if(a.y<-78)a.y=-78; if(a.n<8)a.n=8; if(a.w<wmin)a.w=wmin; if(a.w>wmax)a.w=wmax; } a.k=kind==0xA2?0x4000:0x8000; a.r=rr;
    W3 w=*w0; if(!doact(C,&w,&a))continue; int id=w.nthrow,k=-1; for(int i=0;i<NI;i++)if(w.id[i]==id)k=i; if(k<0||w.it[k].kind!=kind)continue; float d=1e9; It*t=&w.it[k]; int n0=w.step; for(int i=0;i<260&&t->state==1;i++){ if(kind==0xA2){ Vx*v=&w.v[mon]; float e=d3(t->pos[0]-v->cx,t->pos[1]-v->cy,t->pos[2]-v->cz); if(e<d)d=e; } wstep(C,&w,0,0,0); }
    if(kind==0xA2){ if(w.ev[2]==0xA2&&w.ev[1]==mon&&w.ev[0]>=n0)d=0; } else d=t->state==2?d3(t->pos[0]-tx,0,t->pos[2]-tz):1e8; d+=.02f*a.w+.02f*a.n; if(d<bs){ bs=d; *best=a; } }
  return bs; }
/* every crosshair spot: does a ball thrown now from w hit mon? returns number of hits, spots in out */
int hitscan(const Course*C,const W3*w0,int kind,int mon,int*out,int max){ R=C->ram; int n=0; const Vx*v=&w0->v[mon]; float sp[4]={v->cx,v->cy,v->cz,RAD(mon)}; for(int rx=-78;rx<=78;rx+=1)for(int ry=-90;ry<=30;ry+=1){ S s=w0->c; s.rx=rx;s.ry=ry; aim(&s); It t; for(int k=0;k<3;k++)s.te[k]=s.eye[k]; itnew(&s,kind,&t); for(int i=0;i<300&&t.state==1;i++){ int e=itstep(C,s.blk,&t,1,sp); if(e>=4){ if(n<max){out[3*n]=rx;out[3*n+1]=ry;out[3*n+2]=i;} n++; break; } if(kind==0xA2&&t.state!=1)break; } } return n; }
int throwpath(const Course*C,const W3*w0,int kind,int rx,int ry,int mon,float*o){ R=C->ram; const Vx*v=&w0->v[mon]; float sp[4]={v->cx,v->cy,v->cz,RAD(mon)}; S s=w0->c; s.rx=rx;s.ry=ry; aim(&s); It t; for(int k=0;k<3;k++)s.te[k]=s.eye[k]; itnew(&s,kind,&t); int i; for(i=0;i<300&&t.state==1;i++){ int e=itstep(C,s.blk,&t,1,sp); for(int k=0;k<3;k++)o[4*i+k]=t.pos[k]; o[4*i+3]=e; if(e>=4)return i+1; } return i; }
/* snap throw: find inputs from w0 so that the cart lands exactly on the jump near m0 and a ball thrown one step later hits mon. out = 3 ints per step. returns number of steps, 0 if none */
float YB=0,XB=0,CM0=0,CM1=0;
int snapb(const Course*C,const W3*w0,int kind,int mon,float m0,float jmin,int cset,double secs,unsigned long long seed,int*out,int max,float tx,float tz,float tol,double*info){ R=C->ram; rs=seed*2654435761ULL+88172645463325252ULL; for(int i=0;i<20;i++)U(); struct timespec q; clock_gettime(CLOCK_MONOTONIC,&q); double t0=q.tv_sec+q.tv_nsec*1e-9; long n=0,sn=0; const Vx*v=&w0->v[mon]; float sp[4]={v->cx,v->cy,v->cz,RAD(mon)}; int in[3*400];
  for(;;n++){ if(!(n&63)){ clock_gettime(CLOCK_MONOTONIC,&q); if(q.tv_sec+q.tv_nsec*1e-9-t0>secs)break; }
    SHK=0; S s=w0->c; int k=0,x=0,y=0,rr=0,left=(int)(U()*12),cb=0; if(cset&&U()<.85){ do cb=1<<(int)(U()*4); while(!(cset&cb)); } float cm=CM0+U()*(CM1-CM0); int nseg=0; float px=s.pos[0],pz=s.pos[2],vx=0,vz=0; int snap=0;
    while(k<max-2&&s.m<m0+.0004f&&s.blk==w0->c.blk){ int c=0; if(CM0>0&&cb&&s.m>=cm){ c=cb;cb=0;left=0;x=y=0; } else if(left--<=0){ if(cb&&CM0==0){c=cb;cb=0;left=16;x=y=0;} else { x=(int)(U()*157)-78; y=(int)(U()*157)-78; if(U()<.2)x=0; if(U()<.15)y=0; if(YB>0&&U()<YB)y=60+(int)(U()*21); if(XB!=0&&U()<.55&&!cb)x=XB*(45+(int)(U()*36)); if(abs(x)<6)x=0; if(abs(y)<6)y=0; left=3+(int)(U()*(nseg?25:45)); nseg++; rr=0; if(U()<.45){ rr=0x10; left=1+(int)(U()*3); } } }
      c|=rr; in[3*k]=c;in[3*k+1]=x;in[3*k+2]=y;k++; step(C,&s,c,x,y); float dx=s.pos[0]-px,dz=s.pos[2]-pz; px=s.pos[0];pz=s.pos[2]; if(s.m>m0-.0006f&&hypotf(dx,dz)>jmin&&!s.turn){ snap=1; break; } }
    if(!snap||s.thr>0||s.di<0)continue; sn++; int kk=kind==0xA2?0x4000:0x8000; in[3*k]=kk;in[3*k+1]=x;in[3*k+2]=y;k++; int r=step(C,&s,kk,x,y); if(r!=kind)continue; It t; itnew(&s,kind,&t); itstep(C,s.blk,&t,0,0); int ok=0,i; for(i=0;i<300&&t.state==1;i++){ int e=itstep(C,s.blk,&t,kind==0xA2?1:0,sp); if(e>=4){ok=1;break;} } if(kind==0xA3&&t.state==2&&hypotf(t.pos[0]-tx,t.pos[2]-tz)<tol)ok=1; if(tol<0&&U()<.1)ok=2; if(!ok)continue;
    in[3*k]=in[3*k+1]=in[3*k+2]=0;k++; if(kind==0xA2&&ok==1){ W3 w=*w0; wrun(C,&w,k,in); for(int j=0;j<200;j++)wstep(C,&w,0,0,0); if(!(w.ev[1]==mon&&w.ev[2]==0xA2&&w.ev[0]>w0->step+k-2&&w.v[mon].st!=GWALL))continue; } for(int j=0;j<3*k;j++)out[j]=in[j]; info[0]=n;info[1]=sn;info[2]=i;info[3]=s.m;info[4]=s.vel[0];info[5]=s.vel[2]; return k; }
  info[0]=n;info[1]=sn; return 0; }

/* ---- lure search: one more throw for each world of the beam ---- */
static float eta(const W3*w,int i,float gx,float gz){ const Vx*v=&w->v[i]; float x=v->x,z=v->z,t=0; int a=-1; if(v->st==APP||v->st==EAT||v->st==EATC)a=apple((W3*)w,v->tg); if(a<0||w->it[a].state!=2){ int need=v->st==HID?120:v->st==EMG?(int)((37-v->at)*2):0; float bd=590; a=-1; for(int k=0;k<NI;k++){ const It*q=&w->it[k]; if(q->state!=2||q->kind!=0xA3||w->id[k]==v->ap)continue; float d=hypotf(q->pos[0]-x,q->pos[2]-z); if(d<bd&&(170-q->rest)*2>need+d/2.64f+25){bd=d;a=k;} } t+=a>=0?need:need+120; } if(a>=0){ const It*q=&w->it[a]; float d=hypotf(q->pos[0]-x,q->pos[2]-z); if(d>55)t+=(d-50)/2.64f+15; else t-=v->st==EAT?v->at:0; x=q->pos[0]; z=q->pos[2]; } float d=hypotf(gx-x,gz-z)-90; if(d>0)t+=d/2.64f+85*ceilf(d/540); return t; }
float EW=1,MCOST=50000,M0=.3192f,TCOST=.4f;
float lscore(const W3*w,float gx,float gz){ float a=eta(w,4,gx,gz),b=eta(w,5,gx,gz); float mx=a>b?a:b,mn=a>b?b:a; if(mx<0)mx=0; if(mn<0)mn=0; float s=EW*(mx+.6f*mn)+TCOST*w->step+(w->c.m-M0)*MCOST+350*(w->nrand>4?4:w->nrand)+(w->v[3].st!=HID?3000:0); return s; }
int expand(const Course*C,const W3*B,int nb,double secs,unsigned long long seed,float gx,float gz,Act*oa,W3*ow,float*os,int*op,int K,int per,int stall){ rs=seed*2654435761ULL+88172645463325252ULL; for(int i=0;i<20;i++)U(); struct timespec q; clock_gettime(CLOCK_MONOTONIC,&q); double t0=q.tv_sec+q.tv_nsec*1e-9; int n=0; long it=0; Act bst[64]; float bs[64]; for(int i=0;i<nb;i++)bs[i]=1e9;
  for(;;it++){ if(!(it&15)){ clock_gettime(CLOCK_MONOTONIC,&q); if(q.tv_sec+q.tv_nsec*1e-9-t0>secs)break; } int p=(int)(U()*nb); Act a; if(bs[p]>1e8||U()<.35){ a.c=U()<.6?1<<(int)(U()*4):0; a.n=6+(int)(U()*40); a.x=(int)(U()*160)-80; a.y=(int)(U()*160)-80; a.k=0x8000; a.r=U()<.06; a.w=U()<.6?-(int)(U()*stall):(int)(U()*12); } else { a=bst[p]; float s=U()<.5?3:12; a.x+=(int)lround(s*N01()); a.y+=(int)lround(s*N01()); a.n+=(int)lround(s/4*N01()); if(U()<.3)a.w+=(int)(U()*3)-1; if(U()<.05)a.c=U()<.8?1<<(int)(U()*4):0; if(a.x>80)a.x=80; if(a.x<-80)a.x=-80; if(a.y>80)a.y=80; if(a.y<-80)a.y=-80; if(a.n<5)a.n=5; if(a.w<-20)a.w=-20; }
    W3 w=B[p]; if(!doact(C,&w,&a))continue; W3 z=w; int id=w.nthrow; for(int i=0;i<150;i++){ int k=apple(&z,id); if(k<0||z.it[k].state!=1)break; wstep(C,&z,0,0,0); } wstep(C,&z,0,0,0); wstep(C,&z,0,0,0); z.c.m=w.c.m; z.step=w.step; float s=lscore(&z,gx,gz); if(s<bs[p]){bs[p]=s;bst[p]=a;}
    /* keep the best K, at most per of one parent */
    int cnt=0,wi=-1; for(int i=0;i<n;i++)if(op[i]==p){cnt++; if(wi<0||os[i]>os[wi])wi=i;} int j; if(cnt>=per){ if(s>=os[wi])continue; j=wi; } else if(n<K)j=n++; else { j=0; for(int i=1;i<n;i++)if(os[i]>os[j])j=i; if(s>=os[j])continue; } oa[j]=a;ow[j]=w;os[j]=s;op[j]=p; }
  return n; }
/* ---- whole lure at once: anneal all throws, score after the last one ---- */
#define MA 20
static int cl(int v,int a,int b){ return v<a?a:v>b?b:v; }
static int legal(const Act*a){ return 1; }
static void rnda(Act*a,int stall){ a->c=U()<.5?1<<(int)(U()*4):0; a->n=5+(int)(U()*30); a->x=(int)(U()*160)-80; a->y=(int)(U()*160)-80; a->k=0x8000; a->r=U()<.05; a->w=U()<.75?-(int)(U()*stall):(int)(U()*12); }
static void muta(Act*a,float sz,int stall){ double u=U(); if(u<.55){ float s=2+30*sz*U(); a->x=cl(a->x+(int)lround(s*N01()),-80,80); a->y=cl(a->y+(int)lround(s*N01()),-80,80); if(U()<.3)a->n=cl(a->n+(int)lround(3*N01()),4,70); } else if(u<.67)a->n=cl(a->n+(int)lround((1+8*sz)*N01()),4,70); else if(u<.88){ if(U()<.8)a->w=cl(a->w+(int)lround((1+3*sz)*N01()),-stall,20); else a->w=-(int)(U()*stall); } else if(u<.92)a->c=U()<.8?1<<(int)(U()*4):0; else if(u<.94)a->r^=1; else rnda(a,stall); }
static float lookscore(const Course*C,const W3*w0,float gx,float gz){ W3 z=*w0; int id=z.nthrow; for(int i=0;i<150;i++){ int k=apple(&z,id); if(k<0||z.it[k].state!=1)break; wstep(C,&z,0,0,0); } wstep(C,&z,0,0,0); z.c.m=w0->c.m; z.step=w0->step; return lscore(&z,gx,gz); }
float lanneal(const Course*C,const W3*w0,Act*acts,int*na,double secs,unsigned long long seed,float T0,float gx,float gz,int stall,int*evals){ rs=seed*2654435761ULL+88172645463325252ULL; for(int i=0;i<20;i++)U(); struct timespec q; clock_gettime(CLOCK_MONOTONIC,&q); double t0=q.tv_sec+q.tv_nsec*1e-9; W3 P[MA+1],Q[MA+1]; Act A[MA],Bb[MA],G[MA]; int n=*na,ng; memcpy(A,acts,sizeof(Act)*n); P[0]=*w0; for(int i=0;i<n;i++){ P[i+1]=P[i]; doact(C,&P[i+1],&A[i]); } float cur=lookscore(C,&P[n],gx,gz)+15*n,bst=cur; memcpy(G,A,sizeof A); ng=n; int ev=0; double f=0;
  for(;;){ if((ev++&15)==0){ clock_gettime(CLOCK_MONOTONIC,&q); f=(q.tv_sec+q.tv_nsec*1e-9-t0)/secs; if(f>=1)break; } float Te=T0*(1-f)*(1-f)+3; memcpy(Bb,A,sizeof A); int m=n,i0; double u=U(); if(u<.06&&n<MA-1){ i0=(int)(U()*(n+1)); for(int i=n;i>i0;i--)Bb[i]=Bb[i-1]; rnda(&Bb[i0],stall); m=n+1; } else if(u<.14&&n>2){ i0=(int)(U()*n); for(int i=i0;i<n-1;i++)Bb[i]=Bb[i+1]; m=n-1; if(i0>=m)i0=m-1; } else { i0=(int)(n*sqrt(U())); if(i0>=n)i0=n-1; muta(&Bb[i0],1-f,stall); if(U()<.2){ int j=(int)(U()*n); muta(&Bb[j],1-f,stall); if(j<i0)i0=j; } }
    int ok=1; Q[i0]=P[i0]; for(int i=i0;i<m;i++){ Q[i+1]=Q[i]; if(!doact(C,&Q[i+1],&Bb[i])||Q[i+1].c.m>.375f){ok=0;break;} } if(!ok)continue; float g=lookscore(C,&Q[m],gx,gz)+15*m; if(g<=cur||U()<exp((cur-g)/Te)){ cur=g; memcpy(A,Bb,sizeof A); n=m; for(int i=i0;i<m;i++)P[i+1]=Q[i+1]; if(g<bst){ bst=g; memcpy(G,Bb,sizeof A); ng=m; } } }
  memcpy(acts,G,sizeof(Act)*ng); *na=ng; *evals=ev; return bst; }
/* after the last throw: hold the cart with camera presses until 50 steps before the picture, look right, go to emerge time ag. returns 1 if S1 is popping out */
float TQ=34;
int tofin(const Course*C,W3*w,float ag,int*nst){ int q=w->c.di==3?2:1,t=0,need=w->c.di==3?36:53; Vx*v=&w->v[3]; while(t++<400){ if(v->st==EMG&&v->at>=ag-.01f){ if(nst)*nst=t; return t-1>=need; } int late=v->st==EMG&&v->at>=ag-TQ; if(v->st==IDLE||w->nrand>5)return 0; if(w->c.turn){ ST(C,w,0,0,0); continue; } if(late){ if(w->c.di!=3)ST(C,w,w->c.di==2?1:w->c.di==0?2:1,0,0); else ST(C,w,0,0,0); } else { ST(C,w,q,0,0); q=3-q; } if(v->st==HID&&t>150)return 0; } return 0; }
/* rough photo score from places only */
static float adf(float a){ while(a>PI)a-=TAU; while(a<-PI)a+=TAU; return a; }
float HB=48;
float prox(const W3*w){ const float*e=w->c.pos; float d[3],b[3]; for(int i=0;i<3;i++){ const Vx*v=&w->v[3+i]; if(v->st==HID)return 0; float dx=v->x-e[0],dz=v->z-e[2]; d[i]=hypotf(dx,dz)+1; b[i]=atan2f(dx,dz); } float V1=200+800*fminf(1,358*358/(d[0]*d[0])),s=2700,vis=1,far=0; float lat[3]={0,0,0},V[3]; for(int i=1;i<3;i++){ float r=adf(b[i]-b[0]); lat[i]=r*d[i]; float h=HB+35*d[i]/d[0]+(w->v[3+i].st==APP?12:0),o=1-fabsf(lat[i])/h; if(d[i]>d[0]){ V[i]=200+800*fminf(1,325*325/(d[i]*d[i])); if(o>0)V[i]*=1-o; } else { if(o>0)vis-=o; V[i]=200+800*fminf(1,325*325/(d[i]*d[i])); } if(fabsf(r)>.25f)V[i]-=3000*(fabsf(r)-.25f); if(d[i]<(w->v[3+i].st==APP?342:322))far+=6*((w->v[3+i].st==APP?342:322)-d[i]); if(d[i]>500)far+=.5f*(d[i]-500); }
  float o=1-fabsf(lat[1]-lat[2])/75; if(o>0){ if(d[1]>d[2])V[1]*=1-o; else V[2]*=1-o; } if(vis<0)vis=0; return s+2*V1*vis+V[1]+V[2]-far-300*w->nrand; }
float MCAP=.39f,MPEN=0,MT=.352f;
static float mpen(const W3*w){ float d=w->c.m-MT; return d>0?MPEN*d:0; }
float panneal(const Course*C,const W3*w0,Act*acts,int*na,float*agp,double secs,unsigned long long seed,float T0,int stall,int*evals){ rs=seed*2654435761ULL+88172645463325252ULL; for(int i=0;i<20;i++)U(); struct timespec q; clock_gettime(CLOCK_MONOTONIC,&q); double t0=q.tv_sec+q.tv_nsec*1e-9; W3 P[MA+1],Q[MA+1]; Act A[MA],Bb[MA],G[MA]; int n=*na,ng; float ag=*agp,gg=ag; memcpy(A,acts,sizeof(Act)*n); P[0]=*w0; for(int i=0;i<n;i++){ P[i+1]=P[i]; doact(C,&P[i+1],&A[i]); } W3 z=P[n]; float cur=tofin(C,&z,ag,0)?prox(&z)-10*n-mpen(&z):0,bst=cur; memcpy(G,A,sizeof A); ng=n; int ev=0; double f=0;
  for(;;){ if((ev++&15)==0){ clock_gettime(CLOCK_MONOTONIC,&q); f=(q.tv_sec+q.tv_nsec*1e-9-t0)/secs; if(f>=1)break; } float Te=T0*(1-f)*(1-f)+2; memcpy(Bb,A,sizeof A); int m=n,i0; double u=U(); float a2=ag; if(u<.04)a2=28+(int)(U()*3); if(u>.04&&u<.10&&n<MA-1){ i0=(int)(U()*(n+1)); for(int i=n;i>i0;i--)Bb[i]=Bb[i-1]; rnda(&Bb[i0],stall); m=n+1; } else if(u>.1&&u<.16&&n>3){ i0=(int)(U()*n); for(int i=i0;i<n-1;i++)Bb[i]=Bb[i+1]; m=n-1; if(i0>=m)i0=m-1; } else if(u>.16&&u<.18){ i0=(int)(U()*(n-1)); Act t=Bb[i0]; Bb[i0].k=Bb[i0+1].k; Bb[i0+1].k=t.k; } else { i0=(int)(n*sqrt(U())); if(i0>=n)i0=n-1; int k=Bb[i0].k; muta(&Bb[i0],1-f,stall); Bb[i0].k=k; if(U()<.15&&i0<n-1){ int d_=U()<.5?1:-1; Bb[i0].w=cl(Bb[i0].w+d_,-stall,20); Bb[i0+1].w=cl(Bb[i0+1].w-d_,-stall,20); } if(U()<.25){ int j=(int)(U()*n); k=Bb[j].k; muta(&Bb[j],1-f,stall); Bb[j].k=k; if(j<i0)i0=j; } }
    int ok=1; Q[i0]=P[i0]; for(int i=i0;i<m;i++){ Q[i+1]=Q[i]; if(!doact(C,&Q[i+1],&Bb[i])||Q[i+1].c.m>MCAP||Q[i+1].nrand>3){ok=0;break;} } if(!ok)continue; z=Q[m]; if(!tofin(C,&z,a2,0)||z.c.m>MCAP)continue; float g=prox(&z)-10*m-mpen(&z); if(g>=cur||U()<exp((g-cur)/Te)){ cur=g; ag=a2; memcpy(A,Bb,sizeof A); n=m; for(int i=i0;i<m;i++)P[i+1]=Q[i+1]; if(g>bst){ bst=g; memcpy(G,Bb,sizeof A); ng=m; gg=ag; } } }
  memcpy(acts,G,sizeof(Act)*ng); *na=ng; *agp=gg; *evals=ev; return bst; }
/* rest place of an apple for every crosshair spot from this state */
int rests(const Course*C,const S*s0,float*out){ R=C->ram; int n=0; for(int rx=-60;rx<=60;rx+=4)for(int ry=-90;ry<=20;ry+=3){ S s=*s0; s.rx=rx;s.ry=ry; aim(&s); It t; for(int k=0;k<3;k++)s.te[k]=s.eye[k]; itnew(&s,0xA3,&t); int i; for(i=0;i<600&&t.state==1;i++)itstep(C,s.blk,&t,0,0); if(t.state==2){ out[5*n]=rx;out[5*n+1]=ry;out[5*n+2]=t.pos[0];out[5*n+3]=t.pos[2];out[5*n+4]=i;n++; } } return n; }
