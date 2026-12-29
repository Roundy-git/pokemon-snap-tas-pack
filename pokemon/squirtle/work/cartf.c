/* Pokemon Snap cart, view and throw simulator, one call per game step.
   Everything is read from a 4 MB RAM dump of the course; same 32-bit arithmetic and order as the game. */
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <stdlib.h>
#include "/srv/sim/s/sintab.h"
#pragma GCC optimize ("no-fast-math","fp-contract=off")
typedef uint32_t u32; typedef int32_t s32; typedef int64_t i64;
#define PI 3.1415926535897932f
#define TAU 6.283185307179586f
static __thread const uint8_t*R;
static inline u32 W(u32 a){ u32 v; memcpy(&v,R+(a&0x3fffff),4); return __builtin_bswap32(v); }
static inline float F(u32 a){ u32 v=W(a); float f; memcpy(&f,&v,4); return f; }
static inline float sf(float x){ return (float)sin((double)x); }
static inline float cf(float x){ return (float)cos((double)x); }
/* ---- road splines ---- */
static float spd(float x,const float*c){ float v=c[0]*(x*x*x*x)+c[1]*(x*x*x)+c[2]*(x*x)+c[3]*x+c[4]; if(v<0.0f&&v>-0.001f)v=0; return sqrtf(v); }
static float integ(float s,float e,const float*c){ float st=(e-s)/8,sum=0,x; int i; for(x=s+st,i=2;i<9;i++,x+=st){ if(i%2==0)sum+=4.0f*spd(x,c); else sum+=2.0f*spd(x,c); } return (spd(s,c)+sum+spd(e,c))*st/3; }
static float uni(u32 d,float p,int*lvl){ int type=W(d)>>24,n=W(d)&0xffff; u32 pp=W(d+0x10),q=W(d+0x14); float dur=F(d+0xc); int s=0; float low=0,high=1,mid,ct,ct2,tt,c[5]; if(lvl)*lvl=0;
  if(p==1.0f)return 1.0f; while(F(pp+4*(s+1))<p)s++;
  if(type==0){ mid=(p-F(pp+4*s))/(F(pp+4*s+4)-F(pp+4*s)); return (s+mid)/(n-1.0f); }
  for(int i=0;i<5;i++)c[i]=F(q+20*s+4*i); tt=(p-F(pp+4*s))*dur; int k=0;
  while(1){ int up=0; k++; mid=(low+high)*0.5f; ct2=ct=integ(low,mid,c); if(tt<ct+0.00001f)high=mid; else{low=mid;ct2=ct;tt=tt-ct;up=1;}
    if(fabsf(low-high)<0.00001f)break; if(!(tt>ct2+0.00001f||tt<ct2-0.00001f)){ if(up&&lvl)*lvl=k; break; } }
  return (s+mid)/(n-1.0f); }
#define UT 16384
static __thread struct{ u32 d; const uint8_t*r; float*t; } UC[64];
static float unif(u32 d,float p){ if(p>=1.0f)return 1.0f; int h=(d>>2)&63; while(UC[h].t&&(UC[h].d!=d||UC[h].r!=R))h=(h+1)&63; if(!UC[h].t){ UC[h].d=d;UC[h].r=R; float*t=malloc(4*(UT+2)); for(int i=0;i<=UT;i++)t[i]=uni(d,(float)i/UT,0); t[UT+1]=1; UC[h].t=t; } float x=p*UT; int i=(int)x; x-=i; return UC[h].t[i]*(1-x)+UC[h].t[i+1]*x; }
static void path(u32 d,float p,float*o,int*lvl){ float t=unif(d,p); int type=W(d)>>24,n=W(d)&0xffff; u32 pt=W(d+8); int s; float w0,w1,w2,w3; if(t<1.0f){t*=(float)(n-1);s=(short)t;t-=s;}else{s=n-2;t=1.0f;} int b=s;
  if(type==3){ float a=F(d+4),t2=t*t,t3=t2*t; w0=(2*t2-t3-t)*a;w1=(2-a)*t3+(a-3)*t2+1;w2=(a-2)*t3+(3-2*a)*t2+a*t;w3=(t3-t2)*a; }
  else if(type==2){ float q=1-t,t2=t*t,t3=t2*t; w0=q*q*q/6;w1=(3*t3-6*t2+4)/6;w2=(3*(t2-t3+t)+1)/6;w3=t3/6; }
  else if(type==1){ b=s*3; float q=1-t; w0=q*q*q;w1=3*t*q*q;w2=3*t*t*q;w3=t*t*t; } else {w0=1-t;w1=t;w2=w3=0;}
  for(int i=0;i<3;i++)o[i]=F(pt+12*b+4*i)*w0+F(pt+12*b+12+4*i)*w1+F(pt+12*b+24+4*i)*w2+F(pt+12*b+36+4*i)*w3; }
/* ---- course ---- */
#define MB 16
typedef struct{ float inv,time,ini,tar,rate,trate; u32 path; int kind; } A;           /* one animated value */
static __thread float AT;
typedef struct{ A a[10]; float left,passed,speed; u32 list; float rot[3],pos[3],scl[3]; int lv; } N;   /* one edge line of the road */
typedef struct{ int n; u32 desc,gfx,anim[4]; float dur,yaw,wp[3],next; int rev,lines; u32 tree; float ini[4][9]; } B;
typedef struct{ const uint8_t*ram; int nb; B b[MB]; } Course;
#define FIN -1e30f
#define CHG -2e30f
#define OFF -3e30f
static void aset(N*n,u32 list,float skip){ for(int i=0;i<10;i++)n->a[i].kind=0; n->list=list; n->left=CHG; n->passed=skip; AT=skip; }
static void aproc(N*n){ if(n->left==OFF)return; if(n->left==CHG)n->left=-n->passed; else { n->left-=n->speed; n->passed+=n->speed; AT=n->passed; if(n->left>0)return; }
  do{ if(!n->list){ for(int i=0;i<10;i++)if(n->a[i].kind)n->a[i].time+=n->speed+n->left; n->passed=n->left; AT=n->left; n->left=FIN; return; }
    u32 w=W(n->list),c=w>>25,m=(w<<7)>>22; float d=(float)(w&0x7fff);
    switch(c){ case 3:case 4:case 5:case 6:case 8:case 9:case 10:case 11: n->list+=4;
        for(int i=0;i<10&&m;i++,m>>=1) if(m&1){ A*a=&n->a[i]; a->ini=a->tar; a->tar=F(n->list); n->list+=4;
          if(c==3||c==4){ a->kind=2; if(d!=0)a->rate=(a->tar-a->ini)/d; a->trate=0; } else if(c>=10){ a->kind=1; a->inv=d; a->trate=0; }
          else { a->rate=a->trate; if(c<8){a->trate=F(n->list);n->list+=4;} else a->trate=0; a->kind=3; if(d!=0)a->inv=1.0f/d; }
          a->time=-n->left-n->speed; }
        if(c==3||c==5||c==8||c==10)n->left+=d; break;
      case 7: n->list+=4; for(int i=0;i<10&&m;i++,m>>=1) if(m&1){ n->a[i].trate=F(n->list); n->list+=4; } break;
      case 2: n->list+=4; n->left+=d; break;
      case 14: n->list=W(n->list+4); n->passed=-n->left; AT=-n->left; break;
      case 1: n->list=W(n->list+4); break;
      case 12: n->list+=4; for(int i=0;i<10&&m;i++,m>>=1) if(m&1)n->a[i].time+=d; break;
      case 13: n->a[3].path=W(n->list+4); n->list+=8; break;
      case 0: for(int i=0;i<10;i++)if(n->a[i].kind)n->a[i].time+=n->speed+n->left; AT=n->passed; n->left=FIN; return;
      case 15: case 16: n->list+=4; n->left+=d; break;
      case 17: n->list+=4; n->left+=d; for(;m;m>>=1)if(m&1)n->list+=4; break;
      default: n->left=FIN; return; } } while(n->left<=0); }
static void aupd(N*n){ if(n->left==OFF)return; for(int i=0;i<10;i++){ A*a=&n->a[i]; if(!a->kind)continue; if(n->left!=FIN)a->time+=n->speed; float v;
    if(a->kind==2)v=a->ini+a->time*a->rate; else if(a->kind==1)v=a->inv<=a->time?a->tar:a->ini; else { float f16=a->inv*a->inv,f12=a->time*a->time,f18=a->inv*f12,f14=a->time*f12*f16,f20=2.0f*f14*a->inv,f22=3.0f*f12*f16,f24=f14-f18; v=(a->ini*((f20-f22)+1.0f))+(a->tar*(f22-f20))+(a->rate*((f24-f18)+a->time))+(a->trate*f24); }
    if(i<3)n->rot[i]=v; else if(i==3){ if(v<0)v=0; else if(v>1)v=1; path(a->path,v,n->pos,&n->lv); } else if(i<7)n->pos[i-4]=v; else n->scl[i-7]=v; }
  if(n->left==FIN)n->left=OFF; }
static void enter(const B*b,N*n){ for(int i=0;i<b->lines;i++){ if(!b->anim[i]){n[i].left=OFF;continue;} aset(&n[i],b->anim[i],b->rev?b->dur:0); } }
static void nodes(const B*b,N*n){ memset(n,0,sizeof(N)*4); for(int i=0;i<4;i++){ for(int k=0;k<10;k++)n[i].a[k].inv=1; for(int k=0;k<3;k++){n[i].pos[k]=b->ini[i][k];n[i].rot[k]=b->ini[i][3+k];n[i].scl[k]=b->ini[i][6+k];} } enter(b,n); for(int i=0;i<b->lines;i++){aproc(&n[i]);aupd(&n[i]);} }
#define BLK 0x800E6AD0u
int sizecourse(void){ return sizeof(Course); }
int course(Course*C,const uint8_t*ram){ R=ram; memset(C,0,sizeof*C); C->ram=ram; u32 b=W(BLK); while(W(b+8)>>31)b=W(b+8);
  for(int i=0;b>>31&&i<MB;i++,b=W(b+12)){ B*q=&C->b[i]; C->nb=i+1; u32 d=W(b+4),g=W(d); q->gfx=g; q->desc=d; q->n=W(b); for(int k=0;k<3;k++)q->wp[k]=F(d+4+4*k); q->yaw=F(d+0x10); q->rev=W(d+0x14)!=0; q->lines=0; if(!g>>31)continue; u32 an=W(g+0x18); int nl=W(g+0x14); u32 cp=W(b+0x18); q->dur=(float)(s32)W(g+0x1c); if(!an||nl<=0||nl>=4||!cp)continue; q->lines=nl;
    for(int k=0;k<nl;k++){ q->anim[k]=W(an+4*k); u32 o=W(cp+4*k); for(int j=0;j<3;j++){ if(o>>31){ q->ini[k][j]=F(o+0x1c+4*j); } q->ini[k][6+j]=1; } }
    N n[4]; nodes(q,n); }
  for(int i=0;i+1<C->nb;i++) if(C->b[i+1].lines>1){ } return C->nb; }
/* ---- step state ---- */
typedef struct{ int blk; float m,cp,mul,spd,pos[3],rot[3]; N n[4];
  float pitch; int rx,ry; float tgt[3],ax,ay,tsm,dash,sx,sy,yaw,tds,dir,cd4,cosv,sinv,pp[3],vel[3],eye[3],at[3],vib,vibph; int di,turn,zoom,zi,thr,prev,stop,vibon; float ze[3],za[3],zde[3],zda[3],zse,zsa; float fovy,aspect; int thrown; float minp,maxp,vamp,vspd,atime,tdy; int tdz,pht,mpt; float vv[2],ce[3],ca[3],te[3]; int t; } S;
int sizes(void){ return sizeof(S); }
static float spdat(const N*n,int segs,float cp){ return segs==1?n[1].scl[0]:(n[2].scl[0]-n[1].scl[0])*(cp-0.0f)/(1.0f-0.0f)+n[1].scl[0]; }
static void upos(const Course*C,S*s,float m,float cp){ AT=s->atime; const B*b=&C->b[s->blk]; float mt=m<0?0:m>1?1:m,c=cp; if(b->rev){mt=1.0f-mt;c=1.0f-c;} float nv=b->dur*mt; /* animationTime is that of the last line updated */
  float sp=nv-s->atime; for(int i=0;i<b->lines;i++){ s->n[i].speed=sp; aproc(&s->n[i]); aupd(&s->n[i]); } s->atime=AT;
  int sg=b->lines-1; float p[3],r[3],v; if(sg==1){ for(int k=0;k<3;k++){p[k]=s->n[1].pos[k];r[k]=s->n[1].rot[k];} } else for(int k=0;k<3;k++){ p[k]=(s->n[2].pos[k]-s->n[1].pos[k])*(c-0.0f)/(1.0f-0.0f)+s->n[1].pos[k]; r[k]=(s->n[2].rot[k]-s->n[1].rot[k])*(c-0.0f)/(1.0f-0.0f)+s->n[1].rot[k]; } v=spdat(s->n,sg,c);
  float as=v; if(s->blk+1<C->nb&&C->b[s->blk+1].lines>=2){ static __thread N nx[MB][4]; static __thread const uint8_t*nr[MB]; int k=s->blk+1; const B*q=&C->b[k]; if(nr[k]!=C->ram+q->gfx){nodes(q,nx[k]);nr[k]=C->ram+q->gfx;} float c2=q->rev?1.0f-cp:cp; float nv2=spdat(nx[k],q->lines-1,c2); as=v+(nv2-v)*m; }
  float ry=r[1]+b->yaw; if(b->rev)ry+=PI; s->rot[1]=ry; float ca=cf(b->yaw),sa=sf(b->yaw); s->pos[0]=ca*p[0]+sa*p[2]; s->pos[2]=-sa*p[0]+ca*p[2]; s->pos[1]=p[1]; s->rot[0]=r[0]; s->rot[2]=r[2]; s->spd=s->mul*as; }
int move(const Course*C,S*s){ float cp=s->cp<0?0:s->cp>1?1:s->cp,m=s->m<0?0:s->m>1?1:s->m;
  if(s->spd+m>1.0f){ if(s->blk+1>=C->nb||C->b[s->blk+1].lines<2){ upos(C,s,m,cp); s->spd=0; return 1; } m=s->spd+m-1.0f; const B*a=&C->b[s->blk],*b=a+1; for(int k=0;k<3;k++){ float d=(a->wp[k]-b->wp[k])*100.0f; s->pp[k]+=d; s->eye[k]+=d; s->at[k]+=d; s->tgt[k]+=d; s->ce[k]+=d; s->ca[k]+=d; } s->blk++; nodes(b,s->n); enter(b,s->n); s->atime=AT; } else m=s->spd+m;
  upos(C,s,m,cp); s->m=m; return 0; }
static void rotv(float*v,int ax,float a){ float s=sf(a),c=cf(a),x=v[0],y=v[1],z=v[2]; if(ax==0){v[1]=y*c-z*s;v[2]=y*s+z*c;} else if(ax==1){v[0]=x*c+z*s;v[2]=z*c-x*s;} else {v[0]=x*c-y*s;v[1]=x*s+y*c;} }
static const float DL[5]={PI,1.5f*PI,0,PI/2,PI}; float DIRS[4];
static __thread float SHK=0;
static void view(S*s){ float a=s->dir+s->yaw; s->cosv=cf(a); s->sinv=sf(a); if(!s->stop)s->tsm=s->dash*0.0005f*(1.0f+s->cosv*0.25f);
  float e[3]={s->pos[0],s->pos[1]+100.0f+SHK+s->vib,s->pos[2]}; float v[3]={-20.0f*cf(s->pitch)*sf(a),20.0f*sf(s->pitch),20.0f*cf(s->pitch)*cf(a)}; rotv(v,0,s->rot[0]); rotv(v,1,s->rot[1]); rotv(v,2,s->rot[2]); for(int k=0;k<3;k++){s->eye[k]=e[k];s->at[k]=v[k]+e[k];} { float dx=s->at[0]-s->eye[0],dz=s->at[2]-s->eye[2]; if(dx*dx+dz*dz<0.1f){ s->at[0]=s->eye[0]+s->vv[0]; s->at[2]=s->eye[2]+s->vv[1]; } else { s->vv[0]=dx; s->vv[1]=dz; } } for(int k=0;k<3;k++){s->ce[k]=s->eye[k];s->ca[k]=s->at[k];} }
/* screen point of the crosshair -> far point the throw is aimed at (inverse camera matrix) */
static float det3(float m[3][3]){ return m[0][0]*m[1][1]*m[2][2]+m[1][0]*m[2][1]*m[0][2]+m[2][0]*m[0][1]*m[1][2]-m[0][2]*m[1][1]*m[2][0]-m[1][2]*m[2][1]*m[0][0]-m[2][2]*m[0][1]*m[1][0]; }
static void aim(S*s){ const float*e=s->eye,*a=s->at; int NS=sizeof(sSinTable)/2-1; float f=s->fovy*0.008726646f; int A_=(int)(f*651.8986f)&0xfff; float si=sSinTable[A_&NS]; if(A_&0x800)si=-si; A_+=0x400; float co=sSinTable[A_&NS]; if(A_&0x800)co=-co; float cot=co/si,n=10,fr=25600;
  float P[4][4]={{cot/s->aspect,0,0,0},{0,cot,0,0},{0,0,(n+fr)/(n-fr),-1},{0,0,(2.0f*n*fr)/(n-fr),0}};
  float xl=a[0]-e[0],yl=a[1]-e[1],zl=a[2]-e[2],len=-1.0f/sqrtf(xl*xl+yl*yl+zl*zl); xl*=len;yl*=len;zl*=len; float xr=zl,yr=0.0f*xl-0.0f*zl,zr=0.0f*yl-xl; len=1.0f/sqrtf(xr*xr+yr*yr+zr*zr); xr*=len;yr*=len;zr*=len;
  float xu=yl*zr-zl*yr,yu=zl*xr-xl*zr,zu=xl*yr-yl*xr; len=1.0f/sqrtf(xu*xu+yu*yu+zu*zu); xu*=len;yu*=len;zu*=len;
  float V[4][4]={{xr,xu,xl,0},{yr,yu,yl,0},{zr,zu,zl,0},{-(e[0]*xr+e[1]*yr+e[2]*zr),-(e[0]*xu+e[1]*yu+e[2]*zu),-(e[0]*xl+e[1]*yl+e[2]*zl),1}},M[4][4],I[4][4];
  for(int i=0;i<4;i++)for(int j=0;j<4;j++){ float t=0; for(int k=0;k<4;k++)t+=V[i][k]*P[k][j]; M[i][j]=t; }
  for(int i=0;i<4;i++)for(int j=0;j<4;j++){ float m[3][3]; int l=0; for(int k=0;k<4;k++)if(k!=i){ int p=0; for(int q=0;q<4;q++)if(q!=j)m[l][p++]=M[k][q]; l++; } I[j][i]=((i+j)%2?-1.0f:1.0f)*det3(m); }
  float X=(float)s->rx/160.0f,Y=-(float)s->ry/120.0f,Z=0.99f,o[4]; for(int c=0;c<4;c++)o[c]=I[0][c]*X+I[1][c]*Y+I[2][c]*Z+I[3][c]; float w=1.0f/o[3]; for(int k=0;k<3;k++)s->tgt[k]=o[k]*w; }
static float sgn(float x){return x>0?1:x<0?-1:0;}
static void dashu(S*s,int cur){ s->dash=1.0f; if(cur&0x10)s->dash*=3.0f; s->tsm=s->dash*0.0005f*(1.0f+s->cosv*0.25f); }
static void lz(S*s){ float dx=s->ca[0]-s->ce[0],dz=s->ca[2]-s->ce[2]; if(dx*dx+dz*dz<0.1f){ s->ca[0]=s->ce[0]+s->vv[0]; s->ca[2]=s->ce[2]+s->vv[1]; } else { s->vv[0]=dx; s->vv[1]=dz; } }
static void w2p(const S*s,float*p){ float x=p[0]-s->pos[0],y=p[1]-s->pos[1],z=p[2]-s->pos[2],a=sf(-s->rot[1]),c=cf(-s->rot[1]); p[0]=x*c+z*a;p[1]=y;p[2]=z*c-x*a; }
static float norm(float*v){ float l=sqrtf(v[0]*v[0]+v[1]*v[1]+v[2]*v[2]); { float k=1.0f/l; v[0]*=k;v[1]*=k;v[2]*=k; } return l; }
static void fin(S*s,float v){ for(int k=0;k<3;k++){s->eye[k]=s->ce[k];s->at[k]=s->ca[k];} s->eye[1]+=v; s->at[1]+=v; }
static void zoom(S*s,int cur,int prs){ int rel=!(cur&0x2000); float a=sf(s->rot[1]),c=cf(s->rot[1]);
  if(s->zoom==1){ if(s->zi==0){ float dx=s->tgt[0]-s->pos[0],dy=s->tgt[1]-(100.0f+s->pos[1]),dz=s->tgt[2]-s->pos[2],h=sqrtf(dx*dx+dz*dz),a2=sf(-s->rot[1]),c2=cf(-s->rot[1]),x=dx*c2+dz*a2,z=dz*c2-dx*a2,y=(float)atan(x/z); s->pitch=(float)atan(dy/h); y=z>0?TAU-y:PI-y; if(y>TAU)y-=TAU; else if(y<0)y+=TAU; s->yaw=y;
      float e[3]={0,100,0},t[3]={s->tgt[0],s->tgt[1],s->tgt[2]}; w2p(s,t); for(int k=0;k<3;k++)t[k]-=e[k]; norm(t); for(int k=0;k<3;k++){t[k]=20.0f*t[k]+e[k]; s->ze[k]=s->ce[k]; s->za[k]=s->ca[k];} w2p(s,s->ze); w2p(s,s->za); for(int k=0;k<3;k++){s->zde[k]=e[k]-s->ze[k]; s->zda[k]=t[k]-s->za[k];} s->zse=norm(s->zde)/10.0f; s->zsa=norm(s->zda)/10.0f; }
    else { dashu(s,cur); }
    if(s->zi>=10)goto in; if(s->zi>0&&rel)goto in;
    for(int k=0;k<3;k++){ s->ze[k]+=s->zse*s->zde[k]; s->za[k]+=s->zsa*s->zda[k]; }
    s->ce[0]=s->pos[0]+s->ze[0]*c+s->ze[2]*a; s->ce[1]=s->pos[1]+s->ze[1]; s->ce[2]=s->pos[2]-s->ze[0]*a+s->ze[2]*c; s->ca[0]=s->pos[0]+s->za[0]*c+s->za[2]*a; s->ca[1]=s->pos[1]+s->za[1]; s->ca[2]=s->pos[2]-s->za[0]*a+s->za[2]*c; lz(s);
    s->zi++; s->fovy=55.0f-(s->zi-1)*1.5f; s->aspect=(320+4*s->zi)/(float)(240+4*s->zi); fin(s,s->vib); return;
    in: s->di=-1; s->tdz=0; s->zoom=2; s->pht=-1; }
  if(s->zoom==2){ if(s->tdz==1){ s->yaw+=0.1f; if(s->tdy<s->yaw){s->tdz=0;s->yaw=s->tdy;} } else if(s->tdz==2){ s->yaw-=0.1f; if(s->yaw<s->tdy){s->tdz=0;s->yaw=s->tdy;} } else { s->yaw=(float)(s->yaw+s->sx*0.025); if(s->yaw>TAU)s->yaw-=TAU; else if(s->yaw<0)s->yaw+=TAU; }
    s->ce[0]=s->pos[0]; s->ce[1]=s->pos[1]+100.0f+s->vib; s->ce[2]=s->pos[2]; float x=-20.0f*cf(s->pitch)*sf(s->yaw),y=20.0f*sf(s->pitch),z=20.0f*cf(s->pitch)*cf(s->yaw); s->ca[0]=x*c+z*a+s->ce[0]; s->ca[1]=y+s->ce[1]; s->ca[2]=z*c-x*a+s->ce[2]; lz(s); fin(s,0);
    if(!rel){ if(s->pht<0){ if(s->tdz==0&&(prs&0x8000)){ s->thrown=1; s->pht=s->mpt; } } else s->pht--;
      dashu(s,cur); if(prs&8){ if(s->yaw>PI){s->tdz=1;s->tdy=TAU;} else {s->tdz=2;s->tdy=0;} }
      else if(prs&1){ s->tdz=1; double y=s->yaw; if(y>TAU-0.001){s->yaw-=TAU;s->tdy=PI/2;} else if(y>PI*1.5f-0.01)s->tdy=TAU; else if(y>PI-0.01)s->tdy=1.5f*PI; else if(y>PI/2.0f-0.01)s->tdy=PI; else s->tdy=PI/2; }
      else if(prs&2){ s->tdz=2; float y=s->yaw; if(y<0.001f){s->yaw+=TAU;s->tdy=1.5f*PI;} else if(y<PI/2.0f+0.001f)s->tdy=0; else if(y<PI+0.001f)s->tdy=PI/2; else if(y<1.5f*PI+0.001f)s->tdy=PI; else s->tdy=1.5f*PI; }
      return; }
    s->di=-2; s->zoom=3; s->zi=0; s->ax=0; s->ay=0; }
  if(s->zi>0)dashu(s,cur);
  if(s->zi++<10){ float n[3]={s->pos[0],s->pos[1]+100.0f+0.0f,s->pos[2]}; for(int k=0;k<3;k++){ float d=n[k]-s->ce[k]; s->ce[k]=n[k]; s->ca[k]+=d; } lz(s); s->fovy=55.0f-(10.0f-s->zi)*1.5f; s->aspect=(370-4*s->zi)/(float)(290-4*s->zi); fin(s,s->vib); return; }
  s->fovy=55; s->aspect=4/3.f; float v[3]; for(int k=0;k<3;k++)v[k]=s->ca[k]-s->ce[k]; norm(v); rotv(v,2,-s->rot[2]); rotv(v,1,-s->rot[1]); rotv(v,0,-s->rot[0]); s->pitch=(float)asin(v[1]); float g=(float)acos(v[2]/cf(s->pitch)); if(v[0]>0)g=TAU-g; int d=g<PI/4.0f?2:g<PI*3.0f/4.0f?3:g<PI*5.0f/4.0f?0:g<PI*7.0f/4.0f?1:2;
  s->dir=DIRS[d]; if(s->dir<0)s->dir+=TAU; if(d==2)s->yaw=g>PI?g-TAU:g; else s->yaw=g-s->dir; s->dir=DIRS[d]; s->rx=0; s->di=d; s->zoom=0; fin(s,s->vib); }
#define VB if(s->vamp&&!s->vibon){ s->vib=sf(s->vibph)*s->vamp; s->vibph+=s->vspd*PI/180.0f; }
/* buttons: A 8000 B 4000 Z 2000 L 20 R 10 CU 8 CD 4 CL 2 CR 1. Returns item thrown this step (0xA3 apple, 0xA2 ball) */
int step(const Course*C,S*s,int cur,int ix,int iy){ R=C->ram; int prs=cur&~s->prev; s->prev=cur; s->thrown=0; s->t++;
  if(s->di>=0&&((prs&0xE000)||s->zoom))aim(s);                                 /* crosshair sprite, before everything else */
  if(s->t>1){ if(fabsf(s->sx)>0.0005f){ if(s->di>0)s->rx+=(int)(5.0f*s->sx); else s->rx-=(int)(5.0f*s->sx); if(s->rx>60)s->rx=60; else if(s->rx<-60)s->rx=-60; } else if(s->rx>50)s->rx-=3; else if(s->rx<-50)s->rx+=3; s->ry=(int)(s->ay*100.0); }
  int tn=s->turn; if(!tn)move(C,s);
  if(!tn){ if(abs(ix)>=6){ s->sx=(float)(ix/80.0); s->ax+=0.014f*s->sx; if(s->ax>1)s->ax=1; else if(s->ax<-1)s->ax=-1; } else { s->sx=0; if(s->ax>0.8)s->ax=(float)(s->ax-0.03); else if(s->ax<-0.8)s->ax=(float)(s->ax+0.03); }
    if(abs(iy)>=6){ s->sy=-(float)(iy/80.0); if((s->sy<0&&s->pitch<=s->maxp+PI/180.0f)||(s->sy>0&&s->pitch>=s->minp-PI/180.0f))s->ay+=0.02f*s->sy; if(s->ay>0.2f)s->ay=0.2f; else if(s->ay<-0.9f)s->ay=-0.9f; if((s->sy<0&&s->pitch<=s->maxp)||(s->sy>0&&s->pitch>s->minp))s->pitch-=0.015f*s->sy; }
    else { if(s->ay>0.0)s->ay=(float)(s->ay-0.03); else if(s->ay<-0.7)s->ay=(float)(s->ay+0.03); }
    if(!s->stop){ s->cp+=s->sinv*0.005f; if(s->cp>1)s->cp=1; else if(s->cp<0)s->cp=0; s->mul=s->tsm; } else s->mul=0;
    for(int k=0;k<3;k++){ s->vel[k]=s->pos[k]-s->pp[k]; s->pp[k]=s->pos[k]; }
    if((prs&0x2000)&&s->di>=0){ s->di=-2; s->zoom=1; s->zi=0; } }
  int wz=s->zoom;
  for(int k=0;k<3;k++)s->te[k]=s->eye[k];
  if(!wz){ if(s->thr==0&&s->di>=0&&(prs&0xC000)){ s->thrown=(prs&0x4000)?162:163; s->thr=45; } }
  if(!wz&&s->thr>0)s->thr--;
  int c=0; if(!tn&&!wz){ if(prs&8){ s->tds=s->di==0?0.2f:s->di==1?0.1f:-0.1f; s->di=2; c=1; } else if(prs&1){ s->di=(s->di+1)&3; c=1; s->tds=0.1f; } else if(prs&2){ s->di=(s->di+3)&3; c=1; s->tds=-0.1f; }
    dashu(s,cur); if(c){ s->rx=0; s->ax=0; s->yaw=0; s->turn=1; } else if(abs(s->rx)>50)s->yaw=(float)(s->yaw+s->sx*0.03*0.8); }
  if(s->turn){ float t=DIRS[s->di],u=s->dir; int v=0; while(t<0)t+=TAU; while(t>=TAU)t-=TAU; while(u<0)u+=TAU; while(u>=TAU)u-=TAU; if(fabsf(t-u)>fabsf(s->tds))s->dir+=s->tds; else { s->dir=DIRS[s->di]; v++; } t=0.015f*PI; if(fabsf(s->pitch)>t){ if(s->pitch>0)s->pitch-=t; else s->pitch+=t; } else { s->pitch=0; v++; } if(v>=2){ s->tds=0; s->turn=0; } }
  if(wz){ VB zoom(s,cur,prs); } else { static const int up[4]={1,2,3,0},dn[4]={3,0,1,2}; if(s->yaw>0.3f*PI){ s->di=up[s->di]; s->yaw=-0.2f*PI; s->dir=DIRS[s->di]; } else if(s->yaw<-0.3f*PI){ s->di=dn[s->di]; s->yaw=0.2f*PI; s->dir=DIRS[s->di]; } if(s->di==0)s->sx*=-1.0f; view(s); }
  if(!wz)VB
  return s->thrown; }
void init(const Course*C,S*s){ R=C->ram; memset(s,0,sizeof*s); for(int i=0;i<4;i++)DIRS[i]=F(0x80382CD8+4*i); s->cp=0.5f; s->mul=0.0005f; s->tsm=0.0005f; s->dash=1; s->di=2; s->dir=DIRS[2]; s->minp=F(0x80382CEC); s->maxp=F(0x80382CF0); s->thr=3; s->mpt=10; s->fovy=55; s->aspect=4/3.f; nodes(&C->b[0],s->n); enter(&C->b[0],s->n); s->atime=AT; upos(C,s,0,0.5f); view(s); s->tsm=0.0005f; for(int k=0;k<3;k++)s->pp[k]=s->pos[k]; }
void bob(S*s,int n){ while(n-->0)VB }
#include "itemf.c"
