#ifdef FASTC
#include "cartf.c"
#else
#include "/srv/sim/s/cart.c"
#endif
/* Vulpix crowd beside the cart. One call = one game step. Coordinates local to the cart's block. */
enum{IDLE,WALK,RUNC,APP,EAT,FLEE,FALL,LIE,GETUP,HIT,GHIT,REC,PRUN,PEAT,PFALL,PLIE,PGET,PHIT};
typedef struct{ float x,y,z,yaw,at; int an,st,ap,tg,cnt,endf,reached,ended,loops,path,turn; float tx,ty,tz,ex,ez,pd; float cx,cy,cz; int cmd,csrc,hitby,rnd,sent,faced,stopped; int f200; } Vx;
#define NI 8
typedef struct{ S c; Vx v[3]; It it[NI]; int id[NI]; int nit,tdel[NI]; int step; int nthrow; int nrand; int ev[8]; } W3;
int sizew(void){return sizeof(W3);} int sizev(void){return sizeof(Vx);}
static const float ASP[8]={.4f,.8f,1.2f,.5f,.7f,.5f,.35f,.5f}, ALN[8]={40,40,37,15,52,10,45,54};
static int badg(int t){ switch(t){case 0x007F66:case 0x00FF00:case 0x337FB2:case 0x4CCCCC:case 0x7F6633:case 0x7F667F:case 0xFF0000:case 0xFF4C19:case 0xFF7FB2:return 1;} return 0; }
static int walk(const Course*C,int b,Vx*v,float dx,float dz){ Gr g,h; ground(C,b,v->x+dx,v->z+dz,&g); if(badg(g.t))return 1; float l=sqrtf(dx*dx+dz*dz); if(l>0){ ground(C,b,v->x+dx/l*51.0f,v->z+dz/l*51.0f,&h); if(badg(h.t))return 1; } v->x+=dx; v->z+=dz; v->y=g.h; return 0; }
static float wr2(float a){ a-=(int)(a/TAU)*TAU; if(a<0)a+=TAU; return a; }
static int turn(Vx*v,float t,float sp){ float y=wr2(v->yaw),d=t-y; if(fabsf(d)>sp){ float s=d>0?1:-1; if(fabsf(d)>=PI)s=-s; v->yaw=y+s*sp; return 0; } v->yaw=t; return 1; }
static void anim(Vx*v,int a){ if(v->an!=a){ v->an=a; v->at=0; } v->loops=0; }
static int apple(W3*w,int id){ for(int i=0;i<NI;i++)if(w->id[i]==id&&w->it[i].state>0)return i; return -1; }
static float d3(float x,float y,float z){ return sqrtf(x*x+y*y+z*z); }
static void go(W3*w,Vx*v,int s){ /* start of a state, same step */
  v->st=s; v->path=0; v->endf=v->reached=v->ended=0; v->turn=0;
  switch(s){ case IDLE:anim(v,0);break; case APP:if(v->an==2)v->at+=ASP[2];anim(v,v->an);v->path=1;break; case EAT:if(v->an==7)v->at+=ASP[7];anim(v,7);v->path=2;break; case FLEE:anim(v,2);v->path=3;break; case FALL:case PFALL:anim(v,4);break; case LIE:case PLIE:anim(v,5);break; case GETUP:case PGET:anim(v,6);break; case HIT:case GHIT:case PHIT:anim(v,3);break; case REC:v->ap=0;v->cnt=1;break; case PRUN:anim(v,2);v->path=4;v->f200=0;v->sent=1;break; case PEAT:anim(v,7); if(!v->faced){v->faced=1;v->path=5;} break; case WALK:anim(v,1);v->path=0;break; case RUNC:anim(v,2);v->path=0;break; } }
/* RunInteractions. returns 1 if state changed */
static int inter(const Course*C,W3*w,Vx*v){ int s=v->st; int c15=s==IDLE||s==WALK||s==RUNC||s==REC, c16=s==IDLE||s==WALK||s==RUNC||s==EAT;
  if(c15){ int b=-1; float bd=1e30f; for(int i=0;i<NI;i++)if(w->it[i].state>0){ It*t=&w->it[i]; float x=v->x-t->pos[0],y=v->y-t->pos[1],z=v->z-t->pos[2],d=x*x+y*y+z*z; if(d<bd){bd=d;b=i;} } if(b>=0&&w->id[b]!=v->ap&&w->it[b].kind==0xA3&&w->it[b].state==2&&sqrtf(bd)<600.0f){ v->ap=w->id[b]; v->tg=v->ap; go(w,v,APP); return 1; } }
  if(c16&&v->pd<1000.0f/3){ v->tg=-1; go(w,v,FLEE); return 1; } return 0; }
static void state(const Course*C,W3*w,Vx*v){ for(int k=0;k<6;k++){ if(inter(C,w,v))continue; int s=v->st;
    if(s==REC){ if(v->cnt<=0){ go(w,v,IDLE); continue; } return; }
    if(s==APP){ if(v->ended){ go(w,v,v->reached?EAT:IDLE); if(v->st==EAT&&apple(w,v->tg)<0)go(w,v,IDLE); continue; } return; }
    if(s==FLEE){ if(v->ended){ if(v->reached||v->endf){ go(w,v,IDLE); continue; } } return; }
    if(s==PRUN){ if(v->ended){ go(w,v,PEAT); continue; } return; } if(s==PEAT)return;
    if(!v->endf)return; int n=s==FALL?LIE:s==LIE?GETUP:s==GETUP?REC:s==HIT?REC:s==GHIT?IDLE:s==PFALL?PLIE:s==PLIE?PGET:s==PGET?PRUN:s==PHIT?PRUN:s==EAT?(apple(w,v->tg)>=0?EAT:REC):-1;
    if(n<0){ v->rnd=1; w->nrand++; go(w,v,IDLE); return; } int o=v->an; float a=v->at; go(w,v,n); (void)o;(void)a; } }
static float CP[3];
static float head(float dx,float dz,float*ox,float*oz,float len){ if(fabsf(dz)<0.00001f){dx=1;dz=0;} float i=len/sqrtf(dx*dx+dz*dz); dx*=i;dz*=i; if(ox){*ox=dx;*oz=dz;} float h=atan2f(dx,dz); if(h<0)h+=TAU; return h; }
static float hd3(float dx,float dy,float dz){ if(fabsf(dz)<0.00001f){dx=1;dz=0;} float h=atan2f(dx,dz); if(h<0)h+=TAU; return h; }
static void path_(const Course*C,W3*w,Vx*v){ int b=w->c.blk; const float H=(float)(160.0f*0.033); if(!v->path||v->ended)return;
  if(v->path==1){ int i=apple(w,v->tg); if(v->turn==0){ anim(v,2); v->turn=1; }
      if(v->turn==1){ if(i<0){ v->turn=2; } else { It*t=&w->it[i]; float dx,dz,h=head(t->pos[0]-v->x,t->pos[2]-v->z,&dx,&dz,H); if(walk(C,b,v,dx,dz))v->turn=2; else { turn(v,h,0.1f); float d=d3(t->pos[0]-v->x,t->pos[1]-v->y,t->pos[2]-v->z); if(fabsf(d-50.0f)<H||d<50.0f){ v->reached=1; v->turn=2; } else return; } } i=apple(w,v->tg); if(i<0){ v->ended=1; return; } v->ex=hd3(w->it[i].pos[0]-v->x,0,w->it[i].pos[2]-v->z); }
      if(turn(v,v->ex,0.1f)){ v->ended=1; } return; }
  if(v->path==2){ int i=apple(w,v->tg); if(i<0)return; if(v->turn==0){ v->ex=hd3(w->it[i].pos[0]-v->x,0,w->it[i].pos[2]-v->z); v->turn=1; } if(turn(v,v->ex,0.1f))v->turn=0; return; }
  if(v->path==3){ S*s=&w->c; if(v->turn==0){ v->tx=CP[0]; v->ty=CP[1]; v->tz=CP[2]; v->ex=head(v->x-v->tx,v->z-v->tz,&v->cx,&v->cz,H); v->turn=1; v->ez=0; } float dx=sinf(v->ex)*H,dz=cosf(v->ex)*H; if(walk(C,b,v,dx,dz)){v->ended=1;return;} turn(v,v->ex,0.1f); if(d3(v->tx-v->x,v->ty-v->y,v->tz-v->z)>1000.0f){v->reached=1;v->ended=1;} return; }
  if(v->path==4){ for(;;){ float dx=v->tx-v->x,dz=v->tz-v->z; if(dx*dx+dz*dz<H*H){v->ended=1;return;} float h=atan2f(dx,dz); if(h<0)h+=TAU; if(walk(C,b,v,sinf(h)*H,cosf(h)*H)){v->ended=1;return;} turn(v,h,0.1f); dx=v->tx-v->x;dz=v->tz-v->z; if(dx*dx+dz*dz<H*H)v->ended=1; return; } }
  if(v->path==5){ if(v->turn==0){ v->ex=hd3(CP[0]-v->x,0,CP[2]-v->z); v->turn=1; } if(turn(v,v->ex,0.1f)){ v->path=0; } return; } }
#ifndef ORD
#define ORD(k) (k)
#endif
/* one step. cur,ix,iy: controller. returns item thrown */
float ENDW[3][2]={{-3429.2488f,2125.708f},{-3200.1377f,1777.9566f},{-3508.7563f,1826.7374f}};
int wstep(const Course*C,W3*w,int cur,int ix,int iy){ R=C->ram; S*s=&w->c; int b0=s->blk;
  /* the cart moves first; everybody sees its new place */
  S nc=*s; int r=step(C,&nc,cur,ix,iy); if(nc.blk!=b0)for(int k=0;k<3;k++)CP[k]=nc.pos[k]-(C->b[b0].wp[k]-C->b[nc.blk].wp[k])*100.0f; else for(int k=0;k<3;k++)CP[k]=nc.pos[k];
  /* A: updates and commands of the step before */
  for(int i=0;i<3;i++){ Vx*v=&w->v[i]; if(v->st<0)continue; if(v->cnt>0)v->cnt--; if(v->loops>0)v->endf=1; if(v->cmd){ int c=v->cmd; v->cmd=0; if(c==10||c==14){ int i_=-1; for(int k=0;k<NI;k++)if(w->id[k]==v->csrc)i_=k; if(i_<0)c=0; else { It*t=&w->it[i_]; float d=d3(v->x-t->pos[0],v->y-t->pos[1],v->z-t->pos[2]); if(!(d<(c==14?600.0f:150.0f)))c=0; } } int s_=v->st; int free_=s_==IDLE||s_==WALK||s_==RUNC||s_==APP||s_==EAT||s_==FLEE; int pr=s_==PRUN||s_==PEAT||s_==PGET;
        if(c==9){ if(free_||s_==GHIT||s_==REC)go(w,v,FALL); else if(pr)go(w,v,PFALL); }
        else if(c==13){ if(free_||s_==GHIT||s_==REC)go(w,v,HIT); else if(pr)go(w,v,PHIT); }
        else if(c==10){ if(free_)go(w,v,GHIT),v->ap=v->csrc; else if(pr)go(w,v,PHIT); }
        else if(c==14){ if(free_){ v->ap=v->tg=v->csrc; go(w,v,APP); } } 
        else if(c==50){ if(free_&&s_!=EAT)go(w,v,PRUN); } } }
  /* B: distance */
  for(int i=0;i<3;i++){ Vx*v=&w->v[i]; if(v->st<0)continue; v->pd=d3(CP[0]-v->x,CP[1]-v->y,CP[2]-v->z); if(v->pd<60.0f)w->nrand+=9; /* bump: the game stops the cart below 56 */ }
  for(int i=0;i<3;i++){ Vx*v=&w->v[i]; if(v->st>=0)state(C,w,v); }
  /* C: items */
  float sp[12]; int sn=0,si[3]; for(int i=0;i<3;i++){ Vx*v=&w->v[i]; if(v->st<0)continue; sp[4*sn]=v->x; sp[4*sn+1]=v->y+35.8f; sp[4*sn+2]=v->z; sp[4*sn+3]=51.0f; si[sn++]=i; }
  for(int k=0;k<NI;k++){ It*t=&w->it[k]; if(t->state<=0)continue; int e=itstep(C,b0,t,sn,sp); if(e==1){ for(int i=0;i<3;i++){ Vx*v=&w->v[i]; if(v->st<0||v->cmd==9||v->cmd==13)continue; float d=d3(v->x-t->pos[0],v->y-t->pos[1],v->z-t->pos[2]); if(t->kind==0xA3){ if(d<700.0f){v->cmd=14;v->csrc=w->id[k];} } else if(d<250.0f&&!(v->cmd==14&&0)){v->cmd=10;v->csrc=w->id[k];} } }
      else if(e==3&&t->kind==0xA2){ for(int i=0;i<3;i++){ Vx*v=&w->v[i]; if(v->st>=0&&d3(v->x-t->pos[0],v->y-t->pos[1],v->z-t->pos[2])<250.0f){v->cmd=10;v->csrc=w->id[k];} } }
      else if(e>=4){ Vx*v=&w->v[si[e-4]]; v->cmd=t->kind==0xA2?9:13; v->csrc=w->id[k]; w->ev[0]=w->step; w->ev[1]=si[e-4]; w->ev[2]=t->kind; } }
  /* aux: run to the end spot */
  for(int i=0;i<3;i++){ Vx*v=&w->v[i]; if(v->st<0||v->sent)continue; const float*wp=C->b[b0].wp; float ex=ENDW[i][0]-wp[0]*100.0f,ez=ENDW[i][1]-wp[2]*100.0f; float dx=ex-v->x,dz=ez-v->z; if(dx*dx+dz*dz<1000.0f*1000.0f){ if(!v->cmd)v->cmd=50; } }
  for(int i=0;i<3;i++){ Vx*v=&w->v[i]; if(v->st<0)continue; if(v->st==PRUN&&v->turn==0){ const float*wp=C->b[b0].wp; v->tx=ENDW[i][0]-wp[0]*100.0f; v->tz=ENDW[i][1]-wp[2]*100.0f; v->turn=1; } path_(C,w,v); }
  for(int i=0;i<3;i++){ Vx*v=&w->v[i]; if(v->st<0)continue; v->at+=ASP[v->an]; if(v->at>=ALN[v->an]){ v->at-=ALN[v->an]; v->loops++; } }
  /* push */
  { float cx[3],cy[3],cz[3]; for(int i=0;i<3;i++){cx[i]=w->v[i].x;cy[i]=w->v[i].y;cz[i]=w->v[i].z;}
  for(int ii=0;ii<3;ii++){ int i=ORD(ii); Vx*a=&w->v[i]; if(a->st<0||!a->f200)continue; float ax=cx[i],ay=cy[i],az=cz[i]; for(int jj=ii+1;jj<3;jj++){ int j=ORD(jj); Vx*b=&w->v[j]; if(b->st<0||!b->f200)continue; float bx=cx[j],by=cy[j],bz=cz[j]; float d=d3(ax-bx,ay-by,az-bz)-102.0f; if(d<0){ d=-d; float dx,dz; head(ax-bx,az-bz,&dx,&dz,d/2); walk(C,b0,a,dx,dz); cx[i]=a->x;cy[i]=a->y;cz[i]=a->z; head(bx-ax,bz-az,&dx,&dz,d/2); walk(C,b0,b,dx,dz); cx[j]=b->x;cy[j]=b->y;cz[j]=b->z; } } } }
  /* cart */
  *s=nc; if(s->blk!=b0){ float d[3]; for(int k=0;k<3;k++)d[k]=(C->b[b0].wp[k]-C->b[s->blk].wp[k])*100.0f; for(int k=0;k<NI;k++)if(w->it[k].state>0)itshift(C,b0,&w->it[k]); for(int i=0;i<3;i++)if(w->v[i].st>=0){ Vx*v=&w->v[i]; v->x+=d[0];v->z+=d[2]; v->tx+=d[0]; v->tz+=d[2]; } }
  if(r==0xA3||r==0xA2){ int k; for(k=0;k<NI&&w->it[k].state>0;k++); if(k==NI)k=0; itnew(s,r,&w->it[k]); itstep(C,s->blk,&w->it[k],0,0); w->id[k]=++w->nthrow; }
  w->step++; return r; }
int wrun(const Course*C,W3*w,int n,const int*in){ int r=0; for(int i=0;i<n;i++){ int q=wstep(C,w,in[3*i],in[3*i+1],in[3*i+2]); if(q)r=q; } return r; }
