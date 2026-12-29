#include "cartf.c"
#include <stdio.h>
/* the three free Bulbasaurs of River beside the cart. One call = one game step. Coordinates local to the cart's block. */
enum{IDLE,WALK,APP,EAT,FLEE,HIT,PEST};
typedef struct{ float x,y,z,yaw,at; int an,st,ap,tg,endf,reached,ended,loops,lt,path,turn; float ex,cx,cz,bd,px,pz,pd; int cmd,csrc,seq,sub,tk; float bvx,bvz; } Vx;
#define NI 8
#define NV 3
typedef struct{ S c; Vx v[NV]; It it[NI]; int id[NI]; int step,nthrow,nrand,nseq; int ev[8]; } W3;
int sizew(void){return sizeof(W3);} int sizev(void){return sizeof(Vx);}
static const float ASP[10]={1,1,1,1.25f,2.08f,.7f,1,.75f,1,1}, ALN[10]={120,320,50,80,80,80,70,20,142,176};
#define RAD_ 90.0f
void wpos(const Course*C,int b,float*o){ for(int k=0;k<3;k++)o[k]=C->b[b].wp[k]*100.0f; }
static int badg(int t){ switch(t){case 0x007F66:case 0x00FF00:case 0x337FB2:case 0x4CCCCC:case 0x7F6633:case 0x7F667F:case 0xFF0000:case 0xFF4C19:case 0xFF7FB2:return 1;} return 0; }
static int forb(int t){ for(u32 a=0x802E4A60;F(a)!=0;a+=4)if((int)F(a)==t)return 1; return 0; }
static int walkh(const Course*C,int b,Vx*v,float dx,float dz,int gr,float*gh){ Gr g,h; ground(C,b,v->x+dx,v->z+dz,&g); *gh=g.h; if(forb(g.t))return 1; float l=sqrtf(dx*dx+dz*dz); if(l>0){ ground(C,b,v->x+dx/l*RAD_,v->z+dz/l*RAD_,&h); if(forb(h.t))return 1; } v->x+=dx; v->z+=dz; if(gr)v->y=g.h; return 0; }
static int walk(const Course*C,int b,Vx*v,float dx,float dz){ if(v->st==5){ float q; return walkh(C,b,v,dx,dz,1,&q); } Gr g,h; ground(C,b,v->x+dx,v->z+dz,&g); if(badg(g.t))return 1; float l=sqrtf(dx*dx+dz*dz),r=RAD_; if(l>0){ ground(C,b,v->x+dx/l*r,v->z+dz/l*r,&h); if(badg(h.t))return 1; } v->x+=dx; v->z+=dz; v->y=g.h; return 0; }
static float wr2(float a){ a-=(int)(a/TAU)*TAU; if(a<0)a+=TAU; return a; }
static int turn(Vx*v,float t,float sp){ float y=wr2(v->yaw),d=t-y; if(fabsf(d)>sp){ float s=d>0?1:-1; if(fabsf(d)>=PI)s=-s; v->yaw=wr2(y+s*sp); return 0; } v->yaw=t; return 1; }
static void anim(Vx*v,int a,int force){ if(v->an!=a||force){ v->an=a; v->at=0; } else v->at+=ASP[a]; v->loops=0; v->lt=1; }
static int apple(W3*w,int id){ for(int i=0;i<NI;i++)if(w->id[i]==id&&w->it[i].state>0)return i; return -1; }
static float d3(float x,float y,float z){ return sqrtf(x*x+y*y+z*z); }
static float CP[3];
static float head(float dx,float dz,float*ox,float*oz,float len){ if(fabsf(dz)<0.00001f){dx=1;dz=0;} float i=len/sqrtf(dx*dx+dz*dz); dx*=i;dz*=i; if(ox){*ox=dx;*oz=dz;} float h=atan2f(dx,dz); if(h<0)h+=TAU; return h; }
static float hd3(float dx,float dz){ if(fabsf(dz)<0.00001f){dx=1;dz=0;} float h=atan2f(dx,dz); if(h<0)h+=TAU; return h; }
float CT[10][322][3]; void setct(const float*p){ memcpy(CT,p,sizeof CT); }   /* collision centre relative to the feet, per animation frame */
void coll(const Vx*v,float*o){ float t=v->at<0?0:v->at; int i=(int)t; t-=i; const float*p=CT[v->an][i],*q=CT[v->an][i+1]; float x=p[0]+(q[0]-p[0])*t,y=p[1]+(q[1]-p[1])*t,z=p[2]+(q[2]-p[2])*t,s=sinf(v->yaw),c=cosf(v->yaw); o[0]=v->x+x*c+z*s; o[1]=v->y+y; o[2]=v->z-x*s+z*c; }
int REAT=1;
static void go(W3*w,Vx*v,int s){ v->st=s; v->path=0; v->endf=v->reached=v->ended=0; v->turn=0;
  switch(s){ case IDLE:anim(v,0,0);break; case WALK:anim(v,3,0);v->lt=5;v->path=6;break; case APP:v->path=1;break; case EAT:anim(v,9,0);v->path=2;break; case FLEE:anim(v,4,0);v->path=3;break; case HIT:anim(v,6,0);v->sub=0;v->path=4;v->pd=(float)(300.0f*0.033);break; case PEST:anim(v,5,0);break; } }
static void state(W3*w,Vx*v){ for(int k=0;k<6;k++){ int s=v->st;
    if(s==APP){ if(v->ended){ go(w,v,v->reached?EAT:IDLE); continue; } return; }
    if(s==FLEE){ if(v->ended){ go(w,v,IDLE); continue; } return; }
    if(s==WALK&&v->ended){ go(w,v,IDLE); continue; }
    if(!v->endf)return;
    if(s==HIT&&v->sub<2){ v->endf=0; if(++v->sub==1){anim(v,7,0);} else anim(v,8,0); return; }
    if(s==IDLE||s==WALK||(s==EAT&&apple(w,v->tg)<0)){ v->tk=1; w->nrand++; go(w,v,IDLE); return; }
    go(w,v,s==EAT?EAT:IDLE); } }
static void path_(const Course*C,W3*w,Vx*v){ int b=w->c.blk; const float H=(float)(80.0f*0.033); if(!v->path||v->ended)return;
  if(v->path==1){ if(v->turn==0){ anim(v,4,0); v->turn=2; }
      if(v->turn==2){ int i=apple(w,v->tg); if(i<0){ anim(v,3,0); v->ended=1; return; } It*t=&w->it[i]; float dx,dz,h=head(t->pos[0]-v->x,t->pos[2]-v->z,&dx,&dz,H); int bl=walk(C,b,v,dx,dz); if(!bl){ turn(v,h,0.1f); float d=d3(t->pos[0]-v->x,t->pos[1]-v->y,t->pos[2]-v->z); if(!(fabsf(d-70.0f)<H||d<70.0f))return; v->reached=1; } anim(v,3,0); v->ex=hd3(t->pos[0]-v->x,t->pos[2]-v->z); v->turn=3; }
      if(turn(v,v->ex,0.1f))v->ended=1; return; }
  if(v->path==2){ int i=apple(w,v->tg); if(i<0)return; if(v->turn==0){ v->ex=hd3(w->it[i].pos[0]-v->x,w->it[i].pos[2]-v->z); v->turn=1; } if(turn(v,v->ex,0.1f))v->turn=0; return; }
  if(v->path==3){ if(v->turn==0){ int i=apple(w,v->tg); if(i<0){v->ended=1;return;} It*t=&w->it[i]; v->px=t->pos[0]; v->pz=t->pos[2]; v->ex=head(v->x-v->px,v->z-v->pz,&v->cx,&v->cz,H); v->turn=1; } if(walk(C,b,v,v->cx,v->cz)){v->ended=1;return;} turn(v,v->ex,0.1f); if(d3(v->px-v->x,0,v->pz-v->z)>300.0f)v->ended=1; return; }
  if(v->path==4){ float q; const float hs=(float)(400.0f*0.033); walkh(C,b,v,sinf(v->ex)*hs,cosf(v->ex)*hs,0,&q); v->y+=v->pd; v->pd+=(float)(-19.6f*0.033); if(v->pd<0&&v->y<q){ v->y=q; v->ended=1; v->path=0; } return; }
  if(v->path==6){ v->bd=wr2(v->bd+(float)(20.0*0.033)/500.0f); float ny=wr2(v->bd+PI/2),nx=sinf(v->bd)*500.0f+v->cx,nz=cosf(v->bd)*500.0f+v->cz; if(walk(C,b,v,nx-v->px,nz-v->pz)){v->ended=1;return;} v->px=nx; v->pz=nz; turn(v,ny,0.1f); return; } }
static int hears(int s,int c){ switch(s){case HIT:case PEST:return 0;case FLEE:return c!=14;} return 1; }
int wstep(const Course*C,W3*w,int cur,int ix,int iy){ R=C->ram; S*s=&w->c; int b0=s->blk;
  S nc=*s; int r=step(C,&nc,cur,ix,iy);
  for(int i=0;i<NV;i++){ Vx*v=&w->v[i]; if(v->st<0)continue; if(v->loops>=v->lt)v->endf=1; if(v->cmd){ int c=v->cmd; v->cmd=0; if(!hears(v->st,c))continue; if(c==10||c==14){ int i_=-1; for(int k=0;k<NI;k++)if(w->id[k]==v->csrc)i_=k; if(i_<0)continue; It*t=&w->it[i_]; float d=d3(v->x-t->pos[0],v->y-t->pos[1],v->z-t->pos[2]); if(!(d<(c==14?600.0f:150.0f)))continue; v->ap=v->csrc; }
        v->tg=v->csrc; if(c==9)v->ex=atan2f(v->bvx,v->bvz); go(w,v,c==9?HIT:c==13?PEST:c==10?FLEE:APP); } }
  for(int i=0;i<NV;i++){ Vx*v=&w->v[i]; if(v->st>=0)state(w,v); }
  float sp[4*NV]; int sn=0,si[NV]; for(int i=0;i<NV;i++){ Vx*v=&w->v[i]; if(v->st<0)continue; coll(v,&sp[4*sn]); sp[4*sn+3]=RAD_; si[sn++]=i; }
  for(int k=0;k<NI;k++){ It*t=&w->it[k]; if(t->state<=0)continue; float pv0=t->vel[0],pv2=t->vel[2]; int e=itstep(C,b0,t,sn,sp); if(e==1||e==3&&t->kind==0xA2){ for(int i=0;i<NV;i++){ Vx*v=&w->v[i]; if(v->st<0||v->cmd==9||v->cmd==13)continue; float d=d3(v->x-t->pos[0],v->y-t->pos[1],v->z-t->pos[2]); if(t->kind==0xA3){ if(d<700.0f){v->cmd=14;v->csrc=w->id[k];} } else if(d<250.0f){v->cmd=10;v->csrc=w->id[k];} } }
      else if(e>=4){ Vx*v=&w->v[si[e-4]]; v->cmd=t->kind==0xA2?9:13; if(t->kind==0xA2){v->bvx=pv0;v->bvz=pv2;} v->csrc=w->id[k]; w->ev[0]=w->step; w->ev[1]=si[e-4]; w->ev[2]=t->kind; w->ev[3]++; if(t->kind==0xA2)w->ev[4]++; } }
  for(int i=0;i<NV;i++){ Vx*v=&w->v[i]; if(v->st>=0)path_(C,w,v); }
  for(int i=0;i<NV;i++){ Vx*v=&w->v[i]; if(v->st<0)continue; v->at+=ASP[v->an]; if(v->at>=ALN[v->an]){ v->at-=ALN[v->an]; v->loops++; } }
  { int o[NV]; for(int i=0;i<NV;i++)o[i]=i; for(int i=0;i<NV;i++)for(int j=i+1;j<NV;j++)if(w->v[o[j]].seq<w->v[o[i]].seq){int t=o[i];o[i]=o[j];o[j]=t;}
  float c[NV][3]; for(int i=0;i<NV;i++)coll(&w->v[i],c[i]);
  for(int ii=0;ii<NV;ii++){ int i=o[ii]; Vx*a=&w->v[i]; if(a->st<0)continue; float ax=c[i][0],ay=c[i][1],az=c[i][2]; for(int jj=ii+1;jj<NV;jj++){ int j=o[jj]; Vx*b=&w->v[j]; if(b->st<0)continue; float bx=c[j][0],by=c[j][1],bz=c[j][2]; float d=d3(ax-bx,ay-by,az-bz)-2*RAD_; if(d<0){ d=-d; float dx,dz; head(ax-bx,az-bz,&dx,&dz,d/2); walk(C,b0,a,dx,dz); head(bx-ax,bz-az,&dx,&dz,d/2); walk(C,b0,b,dx,dz); coll(a,c[i]); coll(b,c[j]); } } } }
  *s=nc; if(s->blk!=b0){ float d[3]; for(int k=0;k<3;k++)d[k]=(C->b[b0].wp[k]-C->b[s->blk].wp[k])*100.0f; for(int k=0;k<NI;k++)if(w->it[k].state>0)itshift(C,b0,&w->it[k]); for(int i=0;i<NV;i++)if(w->v[i].st>=0){ Vx*v=&w->v[i]; v->x+=d[0];v->y+=d[1];v->z+=d[2];v->cx+=d[0];v->cz+=d[2];v->px+=d[0];v->pz+=d[2]; } }
  if(r==0xA3||r==0xA2){ int k; for(k=0;k<NI&&w->it[k].state>0;k++); if(k==NI)k=0; itnew(s,r,&w->it[k]); itstep(C,s->blk,&w->it[k],0,0); w->id[k]=++w->nthrow; }
  w->step++; return r; }
int wrun(const Course*C,W3*w,int n,const int*in){ int r=0; for(int i=0;i<n;i++){ int q=wstep(C,w,in[3*i],in[3*i+1],in[3*i+2]); if(q)r=q; } return r; }
