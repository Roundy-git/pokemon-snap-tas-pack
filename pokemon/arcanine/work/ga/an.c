#include "ds.c"
#include <time.h>
typedef struct{ int c,n,x,y,k,r,w; } Act;
#define MA 18
static unsigned long long rs; static double U(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return (rs>>11)*(1.0/9007199254740992.0); }
static double N01(void){ return sqrt(-2*log(U()+1e-300))*cos(6.283185307*U()); }
static float adf(float a){ while(a>PI)a-=TAU; while(a<-PI)a+=TAU; return a; }
float GAP=150; int DIL=1,EDG=1; float HF=.33f; float AIMY,AIMP,BT=62.5f; int MODE=1; float QMAX=1.62f; int TAIL=330; int DN=0; int XX; typedef float (*CbT)(void*,float,float); static CbT CBK=0; void setcb(CbT f){CBK=f;} int NREAL=0;
static int stp(const Course*C,W3*w,int b,int x,int y){ return wstep(C,w,b,x,y); }
static void ct(const Course*C,W3*w,int h,int c){ stp(C,w,h|c,0,0); for(int i=0;i<16;i++)stp(C,w,h,0,0); }
/* r: bit 0 = R held; rest = extra view turns that hold the cart (same way as c, or left and right again without c) */
int doact(const Course*C,W3*w,const Act*a){ int h=a->r&1?0x10:0,e=a->r>>1; for(int i=0;i<a->w;i++)stp(C,w,h,0,0); if(a->c)for(int i=0;i<=e;i++)ct(C,w,h,a->c); else for(int i=0;i<e;i++){ ct(C,w,h,2); ct(C,w,h,1); } int g=0; while(w->c.thr>a->n&&g++<60)stp(C,w,h,0,0); for(int i=0;i<a->n;i++)stp(C,w,h,a->x,a->y); g=0; while(w->c.thr>0&&g++<60)stp(C,w,h,a->x,a->y); int r=stp(C,w,h|a->k,a->x,a->y); stp(C,w,h,0,0); return a->k==4?w->flute:(r==0xA3||r==0xA2); }
/* the same, from the real outlines (mask.py): what is hidden, cut off and which one is in the middle */
typedef unsigned long long u64; static u64 MK[8][57][24][80]; static const float MST[8]={5,5,4,2,2,3,1,5}; void loadmk(void){ FILE*f=fopen("/srv/ga/mask.bin","rb"); fread(MK,1,sizeof MK,f); fclose(f); }
#define PC 0.0111606f
#define NB 144
static u64 colr(const u64*m,float c0,float c1,float r0,float s){ /* one picture column: cells c0..c1, rows start r0, s cells per picture row */ u64 a=0; for(int k=0;k<2;k++){ int c=(int)floorf(c0+(c1-c0)*(.22f+.56f*k)); if(c>=0&&c<80)a|=m[c]; } if(!a)return 0; u64 o=0; for(int y=0;y<64;y++){ int i=(int)floorf(r0+(y+.22f)*s),j=(int)floorf(r0+(y+.78f)*s); if((i>=0&&i<64&&(a>>i&1))||(j>=0&&j<64&&(a>>j&1)))o|=1ull<<y; } return o; }
float AIMR; int VIS[3],TOT[3],MAIN;
float geo2(const W3*w){ const S*s=&w->c; float a[3],r[3],sx=0,sz=0,c=0; for(int i=0;i<3;i++){ const Vx*v=&w->v[i]; float dx=v->x-s->eye[0],dz=v->z-s->eye[2]; a[i]=atan2f(dx,dz); r[i]=sqrtf(dx*dx+dz*dz); sx+=sinf(a[i]); sz+=cosf(a[i]); if(r[i]<250)return 6000; } float md=atan2f(sx,sz);
  static __thread u64 F[3][NB],V[3][NB]; int o[3]={0,1,2}; for(int i=0;i<3;i++)for(int j=i+1;j<3;j++)if(r[o[j]]<r[o[i]]){int t=o[i];o[i]=o[j];o[j]=t;}
  const float V0=-.44f; int tot[3];
  for(int i=0;i<3;i++){ const Vx*v=&w->v[i]; float al=adf(a[i]-md); if(fabsf(al)>.9f)return 6000; int an=v->an,k=(int)((v->at<0?0:v->at)/MST[an]+.5f),mx=(int)(ALN[an]/MST[an]); if(k>mx)k=mx; int f=(int)(wr2(v->yaw-a[i])/TAU*24+.5f)%24; const u64*m=MK[an][k][f]; float q=r[i]*cosf(al)/850.0f, u0=tanf(al), vr=(v->y-s->eye[1])/(r[i]*cosf(al)); tot[i]=0; float st=PC*q/.0085f, r0=((V0-vr)*q+.06f)/.0085f;
    for(int x=0;x<NB;x++){ float c0=((x-NB/2)*PC-u0)*q/.0085f+40; if(c0<-3||c0>80){F[i][x]=0;continue;} F[i][x]=colr(m,c0,c0+st,r0,st); tot[i]+=__builtin_popcountll(F[i][x]); } }
  for(int x=0;x<NB;x++){ u64 h=0; for(int i=0;i<3;i++){ V[o[i]][x]=F[o[i]][x]&~h; h|=F[o[i]][x]; if(DIL){ if(x)h|=F[o[i]][x-1]; if(DIL>1&&x<NB-1)h|=F[o[i]][x+1]; } } }
  float best=-1e9; for(int vy=0;vy<=16;vy+=2){ u64 wm=0xFFFFFFFFFFFFull<<vy, cm=0xFFull<<(vy+20); short pf[3][NB+1],pc[3][NB+1]; for(int i=0;i<3;i++){ pf[i][0]=pc[i][0]=0; for(int x=0;x<NB;x++){ pf[i][x+1]=pf[i][x]+__builtin_popcountll(V[i][x]&wm); pc[i][x+1]=pc[i][x]+__builtin_popcountll(V[i][x]&cm); } }
    for(int x=0;x+64<=NB;x++){ int m=-1,mc=0,ce[3]; for(int i=0;i<3;i++)ce[i]=pc[i][x+36]-pc[i][x+28]; for(int i=0;i<3;i++)if(ce[i]>=33)m=i; if(m<0)continue; c=ce[m]<40?20:0; if(w->v[m].st==SHAKE&&w->v[m].at>53.5f)c+=80; float S_=0; for(int i=0;i<3;i++){ int vis=pf[i][x+64-EDG]-pf[i][x+EDG]; float u=vis<4?0:(200+800*((vis>768?768:vis)-4)/764.f)*vis/tot[i]; if(i==m)S_+=2*((w->v[i].st==SHAKE?1200:0)+u); else S_+=u; } S_-=c; if(S_>best){ best=S_; AIMY=md+atanf((x+32-NB/2)*PC); AIMP=atanf(V0+(vy+24)*PC); MAIN=m; for(int i=0;i<3;i++){VIS[i]=pf[i][x+64]-pf[i][x];TOT[i]=tot[i];} } } }
  return best<0?6000:6600-best; }

static float lk(const W3*w,int t){ const S*s=&w->c; float X=s->at[0]-s->eye[0],Y=s->at[1]-s->eye[1],Z=s->at[2]-s->eye[2]; float y=atan2f(X,Z),p=atan2f(Y,sqrtf(X*X+Z*Z)); float a=fabsf(adf(AIMY-y)),b=fabsf(AIMP-p); if(a>1.0f)a=fabsf(a-1.5708f)+.3f; float nd=30+(a>b?a:b)/.022f; return t<nd?25*(nd-t):0; }
int TMAX=95;
static float tail(const Course*C,const W3*w0,int*bt,W3*bw){ W3 w=*w0,pr; float b=-1e9; pr=w; for(int t=0;t<TMAX;t++){ if(w.c.blk+w.c.m>QMAX)break; if(!(w.c.t&1)&&t>=36){ W3 f=w; photo(&f,&pr); int sh=0; for(int i=0;i<3;i++)if(f.v[i].st==SHAKE)sh=1; if(sh||t==36||t==37){ float g=sh?6600-geo2(&f):0; if(!sh){ for(int i=0;i<3;i++){ float dx=f.v[i].x-f.c.eye[0],dz=f.v[i].z-f.c.eye[2]; g+=300-.2f*sqrtf(dx*dx+dz*dz); } } g-=300*w.nrand; if(sh&&g>b)g-=lk(&f,t); if(g>b){b=g;*bt=t;if(bw)*bw=f;} } } pr=w; stp(C,&w,0,0,0); } return b; }
static int cl(int v,int a,int b){ return v<a?a:v>b?b:v; }
static void rnd(Act*a){ a->c=U()<.25?(U()<.5?2:1):0; a->n=14+(int)(U()*30); a->x=(int)(U()*150)-75; a->y=(int)(U()*150)-75; a->k=0x8000; a->r=(U()<.2?2*(1+(int)(U()*2)):0); a->w=U()<.3?(int)(U()*60):0; }
static void mut(Act*a,float sz,int wmx){ double u=U(); if(u<.62){ float s=1.5f+30*sz*U()*U(); a->x=cl(a->x+(int)lround(s*N01()),-75,75); a->y=cl(a->y+(int)lround(s*N01()),-75,75); if(U()<.3)a->n=cl(a->n+(int)lround(4*N01()),8,60); } else if(u<.70)a->n=cl(a->n+(int)lround((1+10*sz)*N01()),8,60); else if(u<.88)a->w=cl(a->w+(int)lround((2+(wmx>250?60:25)*sz)*N01()),0,wmx); else if(u<.94)a->r=(cl((a->r>>1)+(U()<.5?1:-1),0,wmx>250?12:4)<<1); else if(u<.97)a->c=U()<.5?0:U()<.5?1:2; else { int k=a->k,w=a->w; rnd(a); a->k=k; a->w=w; } }
#define WM(B,i) ((i)>0&&B[(i)-1].k==4?520:200)
/* acts: k 0x8000 apple, 0x4000 ball, 4 flute (its n is short). fx: number of first acts kept as they are */
static float PT=10; static float pent(const Act*a,int m){ float p=m*3; for(int i=0;i<m;i++)p+=PT*((a[i].c?1:0)+2*(a[i].r>>1)); return p; }
float anneal2(const Course*C,const W3*w0,Act*acts,int*na,double secs,unsigned long long seed,float T0,int*bt,int fx,int*evals,int maxn){ rs=seed*2654435761ULL+88172645463325252ULL; for(int i=0;i<20;i++)U(); struct timespec q; clock_gettime(CLOCK_MONOTONIC,&q); double t0=q.tv_sec+q.tv_nsec*1e-9; W3*P=malloc(sizeof(W3)*(MA+1)),*Q=malloc(sizeof(W3)*(MA+1)); Act A[MA],B[MA],G[MA]; int n=*na,ng; float cur,bst; int t=0;
  P[0]=*w0; memcpy(A,acts,sizeof(Act)*n); int bad=0; for(int i=0;i<n;i++){ P[i+1]=P[i]; if(!doact(C,&P[i+1],&A[i]))bad=1; } W3 b0; cur=bad?-9000:tail(C,&P[n],&t,&b0); if(CBK&&!bad){ geo2(&b0); cur=CBK(&b0,AIMY,AIMP)-300*b0.nrand; } cur-=pent(A,n); bst=cur; memcpy(G,A,sizeof A); ng=n; int bbt=t,ev=0; double f=0;
  for(;;){ if((ev++&15)==0||CBK){ clock_gettime(CLOCK_MONOTONIC,&q); f=(q.tv_sec+q.tv_nsec*1e-9-t0)/secs; if(f>=1)break; } float Te=T0*(1-f)*(1-f)+4; memcpy(B,A,sizeof A); int m=n,i0; double u=U();
    if(u<.04&&n<maxn){ i0=fx+(int)(U()*(n-fx+1)); if(i0>n-1)i0=n-1; for(int i=n;i>i0;i--)B[i]=B[i-1]; rnd(&B[i0]); m=n+1; if(i0>0&&B[i0-1].k==4){ int h=B[i0+1].w; B[i0].w=0; B[i0+1].w=cl(h,0,200); } }
    else if(u<.08&&n>fx+1){ i0=fx+(int)(U()*(n-fx)); if(A[i0].k==0x4000)continue; for(int i=i0;i<n-1;i++)B[i]=B[i+1]; m=n-1; }
    else if(u<.10&&n>fx+1){ i0=fx+(int)(U()*(n-fx-1)); Act x=B[i0]; B[i0]=B[i0+1]; B[i0+1]=x; }
    else if(u<.12){ int has=0; for(int i=0;i<n;i++)if(A[i].k==4)has=1; if(has||n>=maxn||n<fx+1)continue; i0=fx+(int)(U()*(n-fx)); for(int i=n;i>i0;i--)B[i]=B[i-1]; rnd(&B[i0]); B[i0].k=4; B[i0].n=8; B[i0].x=B[i0].y=0; B[i0].w=(int)(U()*40); m=n+1; }
    else { i0=fx+(int)((n-fx)*sqrt(U())); if(i0>=n)i0=n-1; int w_=B[i0].w; mut(&B[i0],1-f,WM(B,i0)); if(i0+1<m&&U()<.4)B[i0+1].w=cl(B[i0+1].w+w_-B[i0].w,0,WM(B,i0+1)); if(U()<.15){ int j=fx+(int)(U()*(n-fx)); mut(&B[j],1-f,WM(B,j)); if(j<i0)i0=j; } }
    int ok=1; Q[i0]=P[i0]; for(int i=i0;i<m;i++){ Q[i+1]=Q[i]; if(!doact(C,&Q[i+1],&B[i])||Q[i+1].c.blk+Q[i+1].c.m>QMAX||Q[i+1].nrand>1){ok=0;break;} } if(!ok)continue; W3 bw; float g=tail(C,&Q[m],&t,&bw); if(CBK){ if(g<cur-T0*2-90)continue; geo2(&bw); NREAL++; g=CBK(&bw,AIMY,AIMP)-300*bw.nrand; } g-=pent(B,m);
    if(g>=cur||U()<exp((g-cur)/Te)){ cur=g; memcpy(A,B,sizeof A); n=m; for(int i=i0;i<m;i++)P[i+1]=Q[i+1]; if(g>bst){ bst=g; memcpy(G,B,sizeof A); ng=m; bbt=t; } } }
  memcpy(acts,G,sizeof(Act)*ng); *na=ng; *bt=bbt; *evals=ev; free(P);free(Q); return bst; }
