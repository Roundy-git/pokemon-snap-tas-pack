#include "/srv/sim/s/cart.c"
#include <stdio.h>
/* Growlithes of Volcano block 5 beside the cart. One call = one game step. Coordinates local to the cart's block. */
enum{IDLE,WALK,RUNC,ROAR,APP,EAT,SHAKE,HIT,REST,FLEE,JUMP,DANCE};
typedef struct{ float x,y,z,yaw,at; int an,st,ap,tg,endf,reached,ended,loops,lt,path,turn; float ex,cx,cz,bd,px,pz,pd; int cmd,csrc,ty,seq,f200,f800,tk; } Vx;
#define NI 8
#define NV 3
typedef struct{ S c; Vx v[NV]; It it[NI]; int id[NI]; int step,nthrow,nrand,nseq; int ev[8]; int flute; } W3;
int sizew(void){return sizeof(W3);} int sizev(void){return sizeof(Vx);}
/* 0 idle 1 roar 2 walk 3 run 4 hit 5 eat 6 shake 7 jump */
static const float ASP[8]={.5f,.6f,.4f,.35f,.5f,.5f,.7f,.7f}, ALN[8]={135,135,40,20,40,90,55,85};
#define RD 147.0f
#define STOPD 250.0f
#define FLD 1400.0f
#define RUNH ((float)(160.0f*0.033))
static int badg(int t){ switch(t){case 0x007F66:case 0x00FF00:case 0x337FB2:case 0x4CCCCC:case 0x7F6633:case 0x7F667F:case 0xFF0000:case 0xFF4C19:case 0xFF7FB2:return 1;} return 0; }
static int walk(const Course*C,int b,Vx*v,float dx,float dz){ Gr g,h; ground(C,b,v->x+dx,v->z+dz,&g); if(badg(g.t))return 1; float l=sqrtf(dx*dx+dz*dz),r=RD; if(l>0){ ground(C,b,v->x+dx/l*r,v->z+dz/l*r,&h); if(badg(h.t))return 1; } v->x+=dx; v->z+=dz; v->y=g.h; return 0; }
static float wr2(float a){ a-=(int)(a/TAU)*TAU; if(a<0)a+=TAU; return a; }
static int turn(Vx*v,float t,float sp){ float y=wr2(v->yaw),d=t-y; if(fabsf(d)>sp){ float s=d>0?1:-1; if(fabsf(d)>=PI)s=-s; v->yaw=wr2(y+s*sp); return 0; } v->yaw=t; return 1; }
static void anim(Vx*v,int a,int force){ if(v->an!=a||force){ v->an=a; v->at=-ASP[a]; } else v->at+=ASP[a]; v->loops=0; v->lt=1; }
static int apple(W3*w,int id){ for(int i=0;i<NI;i++)if(w->id[i]==id&&w->it[i].state>0)return i; return -1; }
static float d3(float x,float y,float z){ return sqrtf(x*x+y*y+z*z); }
static float CP[3];
static float head(float dx,float dz,float*ox,float*oz,float len){ if(fabsf(dz)<0.00001f){dx=1;dz=0;} float i=len/sqrtf(dx*dx+dz*dz); dx*=i;dz*=i; if(ox){*ox=dx;*oz=dz;} float h=atan2f(dx,dz); if(h<0)h+=TAU; return h; }
static float hd3(float dx,float dy,float dz){ if(fabsf(dz)<0.00001f){dx=1;dz=0;} float h=atan2f(dx,dz); if(h<0)h+=TAU; return h; }

float CT[8][1411][3]; void loadct(void){ FILE*f=fopen("/srv/ga/ct.bin","rb"); fread(CT,1,sizeof CT,f); fclose(f); }
float LAGP=0; static void coll(const Vx*v,float*o){ float at=v->at-LAGP*ASP[v->an]; if(at<0)at+=ALN[v->an]; if(at>=ALN[v->an])at-=ALN[v->an]; float t=(at<0?0:at)*10; int i=(int)t; t-=i; const float*p=CT[v->an][i],*q=CT[v->an][i+1]; float x=p[0]+(q[0]-p[0])*t,y=p[1]+(q[1]-p[1])*t,z=p[2]+(q[2]-p[2])*t,s=sinf(v->yaw),c=cosf(v->yaw); o[0]=v->x+x*c+z*s; o[1]=v->y+y; o[2]=v->z-x*s+z*c; }
static void go(W3*w,Vx*v,int s){ v->st=s; v->path=0; v->endf=v->reached=v->ended=0; v->turn=0;
  switch(s){ case IDLE:anim(v,0,0);break; case ROAR:anim(v,1,1);break; case WALK:anim(v,2,0);v->lt=5;v->path=6;break; case RUNC:anim(v,3,0);v->lt=5;v->path=6;break; case APP:v->path=1;v->lt=9999;break; case EAT:anim(v,5,0);v->path=2;break;
   case SHAKE:anim(v,6,0);v->path=4;break; case HIT:anim(v,4,0);break; case REST:v->ap=0;v->tk=w->step+1;break; case DANCE:anim(v,2,0);v->path=7;v->lt=9999;break; case FLEE:anim(v,3,0);v->path=3;v->lt=9999;w->nrand+=5;break; } }
/* apple lying near, looked up by themselves (command 15), and running from the cart (16) */
static int inter(W3*w,Vx*v){ int s=v->st,nm=s==IDLE||s==WALK||s==RUNC||s==ROAR; if(s==APP&&w->flute&&v->pd<FLD){ go(w,v,DANCE); return 1; } if(!nm&&s!=REST)return 0; int b=-1; float bd=1e30f; for(int i=0;i<NI;i++)if(w->it[i].state>0){ It*t=&w->it[i]; float d=d3(v->x-t->pos[0],v->y-t->pos[1],v->z-t->pos[2]); if(d<bd){bd=d;b=i;} } if(b>=0&&w->id[b]!=v->ap&&w->it[b].kind==0xA3&&w->it[b].state==2&&bd<600.0f){ v->ap=v->tg=w->id[b]; go(w,v,APP); return 1; } if(nm&&w->flute&&v->pd<FLD){ go(w,v,DANCE); return 1; } if(nm&&v->pd<1000.0f/3){ go(w,v,FLEE); return 1; } return 0; }
static void state(W3*w,Vx*v){ for(int k=0;k<6;k++){ if(inter(w,v))continue; int s=v->st;
    if(s==REST){ if(w->step>=v->tk){ go(w,v,IDLE); continue; } return; }
    if(s==APP){ if(v->ended){ go(w,v,v->reached&&apple(w,v->tg)>=0?EAT:IDLE); continue; } return; }
    if(s==FLEE||s==DANCE){ if(v->ended){ go(w,v,IDLE); continue; } return; }
    if((s==WALK||s==RUNC)&&v->ended){ go(w,v,IDLE); continue; }
    if(!v->endf)return;
    if(s==IDLE||s==WALK||s==RUNC||s==ROAR){ w->nrand++; go(w,v,IDLE); return; }
    if(s==JUMP){ go(w,v,SHAKE); v->path=0; v->f200=v->f800=1; return; }
    go(w,v,s==EAT?(apple(w,v->tg)>=0?EAT:REST):s==HIT?REST:IDLE); } }
static void path_(const Course*C,W3*w,Vx*v){ int b=w->c.blk; const float H=RUNH; if(!v->path||v->ended)return;
  if(v->path==1){ int i=apple(w,v->tg);
      if(v->turn==0){ anim(v,3,0); v->turn=2; }
      if(v->turn==2){ if(i<0){ v->ended=1; return; } It*t=&w->it[i]; float dx,dz,h=head(t->pos[0]-v->x,t->pos[2]-v->z,&dx,&dz,H); int bl=walk(C,b,v,dx,dz); if(!bl){ turn(v,h,0.1f); float d=d3(t->pos[0]-v->x,t->pos[1]-v->y,t->pos[2]-v->z); if(!(fabsf(d-STOPD)<H||d<STOPD))return; v->reached=1; } v->ex=hd3(t->pos[0]-v->x,0,t->pos[2]-v->z); v->turn=3; }
      if(turn(v,v->ex,0.1f))v->ended=1; return; }
  if(v->path==2){ int i=apple(w,v->tg); if(i<0)return; if(v->turn==0){ v->ex=hd3(w->it[i].pos[0]-v->x,0,w->it[i].pos[2]-v->z); v->turn=1; } if(turn(v,v->ex,0.1f))v->turn=0; return; }
  if(v->path==4){ int i=apple(w,v->tg); if(v->turn==0){ if(i<0){v->ended=1;return;} v->ex=hd3(w->it[i].pos[0]-v->x,0,w->it[i].pos[2]-v->z); v->turn=1; } if(turn(v,v->ex,0.1f))v->ended=1; return; }
  if(v->path==3){ if(v->turn==0){ v->px=CP[0]; v->pz=CP[2]; v->ex=head(v->x-v->px,v->z-v->pz,&v->cx,&v->cz,H); v->turn=1; } if(walk(C,b,v,v->cx,v->cz)){v->ended=1;return;} turn(v,v->ex,0.1f); if(d3(v->px-v->x,CP[1]-v->y,v->pz-v->z)>1000.0f)v->ended=1; return; }
  if(v->path==7){ if(!w->flute){ v->ended=1; return; } turn(v,hd3(CP[0]-v->x,0,CP[2]-v->z),0.1f); return; }
  if(v->path==5){ float h=(float)(150.0f*0.033); Gr g; v->x+=sinf(v->yaw)*h; v->z+=cosf(v->yaw)*h; ground(C,b,v->x,v->z,&g); v->y=g.h; return; }
  if(v->path==6){ float h=v->st==RUNC?H:(float)(80.0f*0.033); v->bd=wr2(v->bd+h/500.0f); float ny=wr2(v->bd+PI/2),nx=sinf(v->bd)*500.0f+v->cx,nz=cosf(v->bd)*500.0f+v->cz; if(walk(C,b,v,nx-v->px,nz-v->pz)){v->ended=1;return;} v->px=nx; v->pz=nz; turn(v,ny,0.1f); return; } }
float PRE[NV][2],LAGQ=-1,LAGI=-1;
int wstep(const Course*C,W3*w,int cur,int ix,int iy){ R=C->ram; S*s=&w->c; int b0=s->blk;
  S nc=*s; int r=step(C,&nc,cur,ix,iy); if((cur&4)&&!(cur&0x2000)&&!s->zoom){ w->flute=1; } if(r==0xA3||r==0xA2)w->flute=0; if(nc.blk!=b0)for(int k=0;k<3;k++)CP[k]=nc.pos[k]-(C->b[b0].wp[k]-C->b[nc.blk].wp[k])*100.0f; else for(int k=0;k<3;k++)CP[k]=nc.pos[k];
  for(int i=0;i<NV;i++){ Vx*v=&w->v[i]; if(v->st<0)continue; if(v->loops>=v->lt||((v->st==SHAKE||v->st==HIT)&&v->at+ASP[v->an]>=ALN[v->an]-.01f))v->endf=1; if(v->cmd){ int c=v->cmd; v->cmd=0; if(c==10||c==14){ int i_=-1; for(int k=0;k<NI;k++)if(w->id[k]==v->csrc)i_=k; if(i_<0)c=0; else { It*t=&w->it[i_]; float d=d3(v->x-t->pos[0],v->y-t->pos[1],v->z-t->pos[2]); if(!(d<(c==14?600.0f:150.0f)))c=0; } } int s_=v->st;
        int fr=s_==IDLE||s_==WALK||s_==RUNC||s_==ROAR||s_==APP||s_==EAT;
        if(s_==JUMP); else if(c==5){ if(fr&&s_!=EAT)go(w,v,DANCE); } else if(c==9||c==13)go(w,v,HIT); else if(c==10&&(fr||s_==FLEE)){ v->tg=v->csrc; go(w,v,SHAKE); } else if(c==14&&fr){ v->ap=v->tg=v->csrc; go(w,v,APP); } } }
  for(int i=0;i<NV;i++){ Vx*v=&w->v[i]; if(v->st<0)continue; v->pd=d3(CP[0]-v->x,CP[1]-v->y,CP[2]-v->z); }
  for(int i=0;i<NV;i++){ Vx*v=&w->v[i]; if(v->st>=0)state(w,v); }
  float sp[4*NV]; int sn=0,si[NV]; LAGP=LAGI; for(int i=0;i<NV;i++){ Vx*v=&w->v[i]; if(v->st<0||!v->f800)continue; coll(v,&sp[4*sn]); sp[4*sn+3]=RD; si[sn++]=i; } LAGP=0;
  for(int k=0;k<NI;k++){ It*t=&w->it[k]; if(t->state<=0)continue; if(t->rest>=1000){ t->pos[1]-=2; t->rest+=1; if(t->rest>=1060)t->state=0; continue; } if(t->state==2&&t->kind==0xA3){ if(t->rest>170)t->state=0; else t->rest+=.5f; continue; } /* old apples vanish one step after their time */ int e=itstep(C,b0,t,sn,sp); if(e==1&&t->state==0&&t->kind==0xA3&&t->hit!=0xff0000){ t->state=2; t->rest=1000; } /* sinks for 59 steps and still calls them */ if(e==1){ for(int i=0;i<NV;i++){ Vx*v=&w->v[i]; if(v->st<0||v->cmd==9||v->cmd==13)continue; float d=d3(v->x-t->pos[0],v->y-t->pos[1],v->z-t->pos[2]); if(t->kind==0xA3){ if(d<700.0f){v->cmd=14;v->csrc=w->id[k];} } else if(d<250.0f){v->cmd=10;v->csrc=w->id[k];} } }
      else if(e==3&&t->kind==0xA2){ for(int i=0;i<NV;i++){ Vx*v=&w->v[i]; if(v->st>=0&&d3(v->x-t->pos[0],v->y-t->pos[1],v->z-t->pos[2])<250.0f){v->cmd=10;v->csrc=w->id[k];} } }
      else if(e>=4){ Vx*v=&w->v[si[e-4]]; v->cmd=t->kind==0xA2?9:13; v->csrc=w->id[k]; w->ev[0]=w->step; w->ev[1]=si[e-4]; w->ev[2]=t->kind; w->ev[3]++; } }
  for(int i=0;i<NV;i++){ Vx*v=&w->v[i]; if(v->st>=0)path_(C,w,v); }
  for(int i=0;i<NV;i++){ Vx*v=&w->v[i]; if(v->st<0)continue; v->at+=ASP[v->an]; if(v->at>=ALN[v->an]){ v->at-=ALN[v->an]; v->loops++; } }
  for(int i=0;i<NV;i++){ PRE[i][0]=w->v[i].x; PRE[i][1]=w->v[i].z; }
  /* push: works on the collision centres, which move with the body */
  { int o[NV]; for(int i=0;i<NV;i++)o[i]=i; for(int i=0;i<NV;i++)for(int j=i+1;j<NV;j++)if(w->v[o[j]].seq<w->v[o[i]].seq){int t=o[i];o[i]=o[j];o[j]=t;}
  float c[NV][3]; LAGP=LAGQ; for(int i=0;i<NV;i++)coll(&w->v[i],c[i]);
  for(int ii=0;ii<NV;ii++){ int i=o[ii]; Vx*a=&w->v[i]; if(a->st<0||!a->f200)continue; float ax=c[i][0],ay=c[i][1],az=c[i][2]; for(int jj=ii+1;jj<NV;jj++){ int j=o[jj]; Vx*b=&w->v[j]; if(b->st<0||!b->f200)continue; float bx=c[j][0],by=c[j][1],bz=c[j][2]; float d=d3(ax-bx,ay-by,az-bz)-2*RD; if(d<0){ d=-d; float dx,dz; int fa=a->f800,fb=b->f800; if(fb)fa=1; if(!fa&&!fb)continue; float q=(b->f800)?d/2:d; if(fa){ head(ax-bx,az-bz,&dx,&dz,q); walk(C,b0,a,dx,dz); } if(b->f800){ head(bx-ax,bz-az,&dx,&dz,q); walk(C,b0,b,dx,dz); } coll(a,c[i]); coll(b,c[j]); } } } LAGP=0; }
  *s=nc; if(s->blk!=b0){ float d[3]; for(int k=0;k<3;k++)d[k]=(C->b[b0].wp[k]-C->b[s->blk].wp[k])*100.0f; for(int k=0;k<NI;k++)if(w->it[k].state>0)itshift(C,b0,&w->it[k]); for(int i=0;i<NV;i++)if(w->v[i].st>=0){ Vx*v=&w->v[i]; v->x+=d[0];v->y+=d[1];v->z+=d[2];v->cx+=d[0];v->cz+=d[2];v->px+=d[0];v->pz+=d[2]; } }
  if(r==0xA3||r==0xA2){ int k; for(k=0;k<NI&&w->it[k].state>0;k++); if(k==NI)k=0; itnew(s,r,&w->it[k]); itstep(C,s->blk,&w->it[k],0,0); w->id[k]=++w->nthrow; }
  w->step++; return r; }
int wrun(const Course*C,W3*w,int n,const int*in){ int r=0; for(int i=0;i<n;i++){ int q=wstep(C,w,in[3*i],in[3*i+1],in[3*i+2]); if(q)r=q; } return r; }

/* what the photo shows: animation of this step, places and turns and camera of the step before */
/* in the first step of a new animation the picture still shows the old one, moved on */
void photo(W3*f,const W3*p){ for(int i=0;i<NV;i++){ Vx*a=&f->v[i]; const Vx*b=&p->v[i]; if(a->an!=b->an){ a->an=b->an; a->st=b->st; a->at=b->at+ASP[b->an]; if(a->at>=ALN[a->an])a->at-=ALN[a->an]; } } for(int i=0;i<NV;i++){ f->v[i].x=p->v[i].x; f->v[i].y=p->v[i].y; f->v[i].z=p->v[i].z; f->v[i].yaw=p->v[i].yaw; } for(int k=0;k<3;k++){ f->c.eye[k]=p->c.eye[k]; f->c.at[k]=p->c.at[k]; } }
