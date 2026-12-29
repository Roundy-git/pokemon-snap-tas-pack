#ifdef FASTC
#include "cartf.c"
#else
#include "cartx.c"
#endif
#include "swt.h"
#include "offq.h"
/* the 5 Squirtles of Valley (object order A..E = list order below), cart, throws. local coordinates of the cart's block */
enum{HID,SWIM,GONE,FLY,EMG,IDLE,RND,WALKC,APP,EAT,FALL,LIE,GETUP,HIT,AWAY,FLU};
typedef struct{ float x,y,z,yaw,at; int an,st,ap,tg,endf,reached,ended,loops,lt,path,turn,k; float ex,pd,vy,fy; int cmd,csrc,aux,push; float cx,cy,cz; } Vx;
#define NM 5
#define NI 8
typedef struct{ S c; Vx v[NM]; It it[NI]; int id[NI]; int step,nthrow,nrand,ev[8]; float near; int flu,ftm,fst,pc,did,dst; float dp[3]; } W3; /* flute on, press timer, step of last press */
int sizew(void){return sizeof(W3);} int sizev(void){return sizeof(Vx);}
/* 0 idle 1 hop 2 hop 3 walk 4 run 5 applehit 6 fall 7 lie 8 getup 9 notice 10 eat 11 slide 12 swim 13 emerge */
static const float ALN[14]={30,52,48,30,16,60,40,30,52,40,44,36,40,80};
#define RADM 55.0f
static int badg(int t){ switch(t){case 0x007F66:case 0x00FF00:case 0x337FB2:case 0x4CCCCC:case 0x7F6633:case 0x7F667F:case 0xFF0000:case 0xFF4C19:case 0xFF7FB2:return 1;} return 0; }
static void off(W3*w,int m){ Vx*v=&w->v[m]; if(v->st==SWIM||v->st==HID||v->st==GONE)return; const float*o=OFFS[v->an]; int n=OFFN[v->an]; float t=v->at*2; int k=(int)t; float f=t-k; if(k>=n){k=n-1;f=0;} float p[3]; for(int i=0;i<3;i++)p[i]=o[3*k+i]+(k<n-1?f*(o[3*k+3+i]-o[3*k+i]):0); float s=sinf(v->yaw),c=cosf(v->yaw); v->cx=v->x+p[0]*c+p[2]*s; v->cy=v->y+p[1]; v->cz=v->z-p[0]*s+p[2]*c; }
static int walk(const Course*C,int b,Vx*v,float dx,float dz){ Gr g,h; ground(C,b,v->x+dx,v->z+dz,&g); if(badg(g.t&0xffffff))return 1; float l=sqrtf(dx*dx+dz*dz); if(l>0){ ground(C,b,v->x+dx/l*RADM,v->z+dz/l*RADM,&h); if(badg(h.t&0xffffff))return 1; } v->x+=dx; v->z+=dz; v->y=g.h; return 0; }
static float wr2(float a){ a-=(int)(a/TAU)*TAU; if(a<0)a+=TAU; return a; }
static int turn(Vx*v,float t,float sp){ float y=wr2(v->yaw),d=t-y; if(fabsf(d)>sp){ float s=d>0?1:-1; if(fabsf(d)>=PI)s=-s; v->yaw=y+s*sp; return 0; } v->yaw=t; return 1; }
static void anim(Vx*v,int a){ if(v->an!=a){ v->an=a; v->at=0; } else v->at+=.5f; v->loops=0; v->endf=0; v->lt=1; }
static int apple(W3*w,int id){ for(int i=0;i<NI;i++)if(w->id[i]==id&&w->it[i].state>0)return i; return -1; }
static float d3(float x,float y,float z){ return sqrtf(x*x+y*y+z*z); }
static float head(float dx,float dz,float*ox,float*oz,float len){ if(fabsf(dz)<0.00001f){dx=1;dz=0;} float i=len/sqrtf(dx*dx+dz*dz); dx*=i;dz*=i; if(ox){*ox=dx;*oz=dz;} float h=atan2f(dx,dz); if(h<0)h+=TAU; return h; }
static float hd3(float dx,float dz){ if(fabsf(dz)<0.00001f){dx=1;dz=0;} float h=atan2f(dx,dz); if(h<0)h+=TAU; return h; }
static __thread float CP[3];
static void go(W3*w,Vx*v,int s){ v->st=s; v->endf=0; v->reached=v->ended=0; v->turn=0;
  switch(s){ case SWIM:v->k=-1;v->an=12;v->at=0;break; case FLY:v->path=6;v->turn=0;break; case EMG:anim(v,13);v->path=3;v->ex=hd3(CP[0]-v->x,CP[2]-v->z);break;
    case IDLE:v->push=1;v->path=0;anim(v,0);break; case RND:w->nrand++;v->path=0;anim(v,0);v->lt=99;break; case WALKC:w->nrand++;v->path=0;anim(v,3);v->lt=5;break;
    case APP:anim(v,3);v->path=1;break; case FLU:anim(v,3);v->path=4;break; case EAT:anim(v,10);v->path=2;break; case FALL:v->path=0;anim(v,6);break; case LIE:anim(v,7);v->lt=3;break; case GETUP:anim(v,8);break; case HIT:v->path=0;anim(v,5);break; case GONE:v->path=0;break; } }
static int inter(W3*w,Vx*v){ int s=v->st; if(s==IDLE||s==RND||s==WALKC){ int b=-1; float bd=1e30f; for(int i=0;i<NI;i++)if(w->it[i].state>0){ It*t=&w->it[i]; float d=(v->x-t->pos[0])*(v->x-t->pos[0])+(v->y-t->pos[1])*(v->y-t->pos[1])+(v->z-t->pos[2])*(v->z-t->pos[2]); if(d<bd){bd=d;b=i;} }
    if(b>=0&&w->id[b]!=v->ap&&w->it[b].kind==0xA3&&w->it[b].state==2&&sqrtf(bd)<600.0f){ v->ap=v->tg=w->id[b]; go(w,v,APP); return 1; } if(w->flu&&v->pd<1400.0f){ go(w,v,FLU); return 1; } }
  if(s==HID&&v->pd<700.0f){ go(w,v,SWIM); return 0; } if(s==SWIM&&v->pd<200.0f){ go(w,v,GONE); return 0; } return 0; }
static void state(const Course*C,W3*w,Vx*v){ for(int k=0;k<6;k++){ if(inter(w,v))continue; int s=v->st; if(s==HID||s==GONE||s==SWIM||s==RND)return;
    if(s==FLY){ if(v->ended){ Gr g; ground(C,w->c.blk,v->x,v->z,&g); int t=g.t&0xffffff; go(w,v,t==0x337FB2||t==0x007F66?GONE:EMG); return; } return; }
    if(s==APP){ if(v->ended){ go(w,v,v->reached?EAT:IDLE); continue; } return; }
    if(s==FLU){ if(v->ended){ go(w,v,IDLE); continue; } return; }
    if(!v->endf)return;
    if(s==EAT){ int i=apple(w,v->tg); if(i>=0){ w->it[i].state=0; w->did=v->tg; w->dst=w->step; memcpy(w->dp,w->it[i].pos,12); } go(w,v,IDLE); continue; }
    if(s==GETUP){ w->near=0; } /* it would now run 300 units away: not modelled, plan refused */ go(w,v,s==EMG||s==HIT||s==GETUP?IDLE:s==FALL?LIE:s==LIE?GETUP:RND); } }
static void path_(const Course*C,W3*w,Vx*v,int m){ int b=w->c.blk; const float H=(float)(80.0f*0.033);
  if(v->st==SWIM){ if(++v->k>=SWN[m]){ go(w,v,GONE); return; } const float*p=SWT[m][v->k]; v->x=p[0]; v->y=p[1]; v->z=p[2]-(b?4000.0f:0); v->cx=v->x+p[3]; v->cy=v->y+p[4]; v->cz=v->z+p[5]; return; }
  if(!v->path||v->ended)return;
  if(v->path==6){ const float h=(float)(600.0f*0.033); if(!v->turn){ v->vy=(float)(150.0f*0.033); v->turn=1; } Gr g; ground(C,b,v->x+sinf(v->fy)*h,v->z+cosf(v->fy)*h,&g); v->x+=sinf(v->fy)*h; v->z+=cosf(v->fy)*h; v->y+=v->vy; v->vy+=(float)(-9.8f*0.033); if(v->vy<0&&v->y<g.h){ v->y=g.h; v->ended=1; } return; }
  if(v->path==4){ if(!w->flu||v->pd>1400.0f){ v->ended=1; return; } turn(v,hd3(CP[0]-v->x,CP[2]-v->z),0.1f); return; }
  if(v->path==3){ turn(v,v->ex,0.1f); return; }
  if(v->path==1){ int i=apple(w,v->tg); if(v->turn==0){ if(i>=0)v->ex=hd3(w->it[i].pos[0]-v->x,w->it[i].pos[2]-v->z); v->turn=1; }
      if(v->turn==1){ if(!turn(v,v->ex,0.1f))return; anim(v,9); v->turn=2; }
      if(v->turn==2){ if(!v->endf)return; anim(v,4); v->lt=99999; v->turn=3; }
      It gone; if(i<0){ if(w->did!=v->tg||w->dst!=w->step){ v->ended=1; return; } memcpy(gone.pos,w->dp,12); } It*t=i<0?&gone:&w->it[i]; float dx,dz,h=head(t->pos[0]-v->x,t->pos[2]-v->z,&dx,&dz,H); if(walk(C,b,v,dx,dz)){ v->ended=1; return; } turn(v,h,0.1f); float d=d3(t->pos[0]-v->x,t->pos[1]-v->y,t->pos[2]-v->z); if(fabsf(d-50.0f)<H||d<50.0f){ v->reached=1; v->ended=1; } return; }
  if(v->path==2){ int i=apple(w,v->tg); if(v->turn==0){ if(i<0)return; v->ex=hd3(w->it[i].pos[0]-v->x,w->it[i].pos[2]-v->z); v->turn=1; } if(turn(v,v->ex,0.1f))v->turn=0; return; } }
int FLEN=100000;
int wstep(const Course*C,W3*w,int cur,int ix,int iy){ R=C->ram; S*s=&w->c; int b0=s->blk;
  S nc=*s; int r=step(C,&nc,cur,ix,iy); for(int k=0;k<3;k++)CP[k]=nc.pos[k]-(C->b[b0].wp[k]-C->b[nc.blk].wp[k])*100.0f;
  if((cur&4)&&!(w->pc&4)&&w->ftm==0){ w->flu=1; w->ftm=45; w->fst=w->step; } else if(r==0xA3||r==0xA2){ w->flu=0; w->ftm=0; } if(w->ftm>0)w->ftm--; w->pc=cur; if(w->flu&&w->step-w->fst>=FLEN)w->flu=0;
  for(int i=0;i<NM;i++){ Vx*v=&w->v[i]; if(v->loops>=v->lt)v->endf=1; if(v->cmd){ int c=v->cmd,s_=v->st; v->cmd=0; int f=s_==IDLE||s_==RND||s_==WALKC;
        if(c==9){ if(s_==SWIM)go(w,v,FLY); else if(f||s_==APP||s_==EAT||s_==GETUP||s_==FLU)go(w,v,FALL); }
        else if(c==13){ if(s_==SWIM)go(w,v,GONE); else if(f||s_==APP||s_==EAT||s_==GETUP||s_==FLU)go(w,v,HIT); }
        else if(c==26){ if(f)go(w,v,WALKC); }
        else if(c==14&&f){ int k=apple(w,v->csrc); if(k<0)continue; It*t=&w->it[k]; if(!(d3(v->x-t->pos[0],v->y-t->pos[1],v->z-t->pos[2])<600.0f))continue; v->ap=v->tg=v->csrc; go(w,v,APP); } } }
  for(int i=0;i<NM;i++){ Vx*v=&w->v[i]; v->pd=d3(CP[0]-v->x,CP[1]-v->y,CP[2]-v->z); if(v->st!=GONE&&v->st!=HID&&v->pd-RADM<w->near)w->near=v->pd-RADM; }
  for(int i=0;i<NM;i++)state(C,w,&w->v[i]);
  float sp[4*NM]; int sn=0,si[NM]; for(int i=0;i<NM;i++){ Vx*v=&w->v[i]; if(v->st==HID||v->st==GONE||(v->st==SWIM&&v->k<0))continue; sp[4*sn]=v->cx; sp[4*sn+1]=v->cy; sp[4*sn+2]=v->cz; sp[4*sn+3]=RADM; si[sn++]=i; }
  for(int k=0;k<NI;k++){ It*t=&w->it[k]; if(t->state<=0)continue; float ov[3]={t->vel[0],t->vel[1],t->vel[2]}; int e=itstep(C,b0,t,sn,sp); if(e==1&&t->kind==0xA3){ for(int i=0;i<NM;i++){ Vx*v=&w->v[i]; if(v->st<EMG||v->cmd==9||v->cmd==13)continue; float d=d3(v->x-t->pos[0],v->y-t->pos[1],v->z-t->pos[2]); if(d<700.0f){v->cmd=14;v->csrc=w->id[k];} } }
      else if(e>=4){ Vx*v=&w->v[si[e-4]]; v->cmd=t->kind==0xA2?9:13; v->csrc=w->id[k]; v->fy=atan2f(ov[0],ov[2]); w->ev[0]=w->step; w->ev[1]=si[e-4]; w->ev[2]=t->kind; w->ev[3]++; } }
  for(int i=0;i<NM;i++)path_(C,w,&w->v[i],i);
  for(int i=0;i<NM;i++){ Vx*v=&w->v[i]; if(v->st<EMG&&v->st!=SWIM&&v->st!=FLY)continue; v->at+=.5f; if(v->at>=ALN[v->an]){ v->at-=ALN[v->an]; v->loops++; } }
  for(int i=0;i<NM;i++)off(w,i);
  for(int i=0;i<NM;i++){ Vx*a=&w->v[i]; if(!a->push||a->st==GONE)continue; float ax=a->cx,ay=a->cy,az=a->cz; for(int j=i+1;j<NM;j++){ Vx*b=&w->v[j]; if(!b->push||b->st==GONE)continue; float bx=b->cx,by=b->cy,bz=b->cz,d=d3(ax-bx,ay-by,az-bz)-2*RADM; if(d<0){ d=-d; if(!a->cmd)a->cmd=26; if(!b->cmd)b->cmd=26; float dx,dz; head(ax-bx,az-bz,&dx,&dz,d/2); walk(C,b0,a,dx,dz); off(w,i); head(bx-ax,bz-az,&dx,&dz,d/2); walk(C,b0,b,dx,dz); off(w,j); } } }
  *s=nc; if(s->blk!=b0){ float o[3]; for(int k=0;k<3;k++)o[k]=(C->b[b0].wp[k]-C->b[s->blk].wp[k])*100.0f; for(int i=0;i<NM;i++){ Vx*v=&w->v[i]; v->x+=o[0];v->y+=o[1];v->z+=o[2];v->cx+=o[0];v->cy+=o[1];v->cz+=o[2]; } for(int k=0;k<NI;k++)if(w->it[k].state>0)itshift(C,b0,&w->it[k]); }
  if(r==0xA3||r==0xA2){ int k; for(k=0;k<NI&&w->it[k].state>0;k++); if(k==NI)k=0; itnew(s,r,&w->it[k]); itstep(C,s->blk,&w->it[k],0,0); w->id[k]=++w->nthrow; }
  w->step++; return r; }
void winit(W3*w,const S*c){ memset(w,0,sizeof *w); w->c=*c; w->near=1e9; for(int i=0;i<NM;i++){ Vx*v=&w->v[i]; v->x=HPOS[i][0];v->y=HPOS[i][1];v->z=HPOS[i][2]; v->st=HID; v->yaw=2.76f; } }
int wrun(const Course*C,W3*w,int n,const int*in){ int r=0; for(int i=0;i<n;i++){ int q=wstep(C,w,in[3*i],in[3*i+1],in[3*i+2]); if(q)r=q; } return r; }
#include <time.h>
#include <stdio.h>
#include "sqs.c"
void offp(W3*w,int m){off(w,m);}
