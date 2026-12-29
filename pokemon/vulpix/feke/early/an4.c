#include "vs.c"
#include <time.h>
typedef struct{ int c,n,x,y,k,r,w; } Act;
#define MA 14
static unsigned long long rs; static double U(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return (rs>>11)*(1.0/9007199254740992.0); }
static double N01(void){ return sqrt(-2*log(U()+1e-300))*cos(6.283185307*U()); }
static float val(float p){ if(p<4)return 0; return 200+800*((p>768?768:p)-4)/764; }
static float adf(float a){ while(a>PI)a-=TAU; while(a<-PI)a+=TAU; return a; }
#include "sprb.h"
#include <stdio.h>
static unsigned long long SPR[NF][3][24][64]; void spinit(void){ FILE*f=fopen("/srv/v/spr.bin","rb"); fread(SPR,1,sizeof SPR,f); fclose(f); }
#define CW 150
#define CH 90
#define NB 18
#define BR 5
static const float AC=.0115f; float KPX=1.18f; float FEK=0, FARK=0; float AIMY,AIMP; typedef float (*CbT)(void*,float,float); static CbT CBK=0; void setcb(CbT f){CBK=f;} int NREAL=0;
static float fk(const W3*w){ int e=0,d=0,h=0; for(int i=0;i<3;i++){ int a=w->v[i].an; if(a==7)e++; else if(a==4||a==5||(a==6&&w->v[i].at<25))d++; else if(a==3)h++; } return FEK*((e>=1)+(d>=1)+((e>=1&&d>=1&&(e>=2||h>=1||d>=2))?1:0)); }
/* guess of the photo score: silhouettes put in front of each other. out: visible parts, main, clr, tot */
static const Course*GC; float TMAR=26; static float guess_(const W3*w,float*out,int ter){ const S*s=&w->c; float d[3],f[3],th[3],D[3],px[3]; int o[3]={0,1,2}; float far=0; for(int i=0;i<3;i++){ const Vx*v=&w->v[i]; if(v->st<0)return -9e3; float dx=v->x-s->pos[0],dz=v->z-s->pos[2]; d[i]=sqrtf(dx*dx+dz*dz)+1; f[i]=atan2f(dx,dz); float dy=v->y+30-s->pos[1]-100; th[i]=atan2f(dy,d[i]); D[i]=sqrtf(d[i]*d[i]+dy*dy); if(d[i]>400)far+=.35f*(d[i]-400); if(d[i]<130)far+=6*(130-d[i]); if(FARK>0&&d[i]>362)far+=FARK*(d[i]-362); }
  for(int i=0;i<3;i++)for(int j=i+1;j<3;j++)if(d[o[j]]<d[o[i]]){int t=o[i];o[i]=o[j];o[j]=t;}
  float a1=adf(f[1]-f[0]),a2=adf(f[2]-f[0]); float lo=fminf(0,fminf(a1,a2)),hi=fmaxf(0,fmaxf(a1,a2)); float mid=f[0]+(lo+hi)/2; if(hi-lo>.5f)far+=600*(hi-lo-.5f); if(hi-lo>1.2f)return -500-300*(hi-lo)-far+0; float tm=(th[0]+th[1]+th[2])/3;
  unsigned char cv[CH][CW]; memset(cv,0,sizeof cv); int col[3][NB+1][CW+1]; memset(col,0,sizeof col); int tot[3]; float V[3],clr[3],cxs[3];
  for(int q=0;q<3;q++){ int i=o[q]; const Vx*v=&w->v[i]; int k=(int)(v->at/SDT[v->an]+.5f); if(k>=SNF[v->an])k=SNF[v->an]-1; if(k<0)k=0; int p=d[i]>295?2:d[i]>222?1:0; float t=adf(v->yaw-f[i])/TAU*24; int y=((int)floorf(t+.5f)+48)%24; const unsigned long long*sp=SPR[SB[v->an]+k][p][y]; float hm[17]; if(ter){ float lx=cosf(f[i]),lz=-sinf(f[i]),ey=s->pos[1]+100; for(int c=0;c<17;c++){ float u=(c-8)*16.0f,X=v->x+u*lx,Z=v->z+u*lz; hm[c]=-1e9f; for(int j=0;j<5;j++){ float tt=j==4?1-25/d[i]:.45f+.14f*j; Gr g; ground(GC,s->blk,s->pos[0]+tt*(X-s->pos[0]),s->pos[2]+tt*(Z-s->pos[2]),&g); float h=(g.h-ey*(1-tt))/tt; if(h>hm[c])hm[c]=h; } hm[c]-=TMAR+v->y+30; } } float cx=adf(f[i]-mid)/AC+CW/2,cy=(th[i]-tm)/AC+CH/2; cxs[i]=cx; float R=128.0f/D[i]/AC, st=AC*D[i]/4.0f; int x0=(int)(cx-R),x1=(int)(cx+R)+1,y0=(int)(cy-R),y1=(int)(cy+R)+1; int n=0; int sxt[400]; if(x1-x0>398)x1=x0+398; for(int xx=x0;xx<x1;xx++)sxt[xx-x0]=(int)((xx+.5f-cx)*st+1032)-1000; for(int yy=y0;yy<y1;yy++){ int sy=(int)((yy+.5f-cy)*st+1032)-1000; if(sy<0||sy>=64)continue; unsigned long long rw=sp[sy]; if(!rw)continue; int lo=__builtin_ctzll(rw),hi=63-__builtin_clzll(rw); int xa=(int)((lo-32)/st+cx-1.5f),xb=(int)((hi+1-32)/st+cx+1.5f); if(xa<x0)xa=x0; if(xb>x1)xb=x1; int iny=yy>=0&&yy<CH; int*cr=col[i][iny?yy/BR+1:0]; unsigned char*cw=cv[iny?yy:0]; float sh=(sy-31.5f)*4; for(int xx=xa;xx<xb;xx++){ int sx=sxt[xx-x0]; if(sx<0||sx>=64||!(rw>>sx&1))continue; n++; if(!iny||xx<0||xx>=CW||cw[xx])continue; if(ter&&sh<hm[(sx*4+8)/16])continue; cr[xx+1]++; cw[xx]=i+1; } } tot[i]=n; for(int r=1;r<=NB;r++){ int*c0=col[i][r-1],*c1=col[i][r],g=0; for(int x=1;x<=CW;x++){ g+=c1[x]; c1[x]=g+c0[x]; } } }
  float best=-9e3; int bi=0; if(out)memset(out,0,40);
  for(int m=0;m<3;m++){ const Vx*v=&w->v[m]; float p; if(v->an==7)p=1000; else if(v->an>=4&&v->an<=6)p=800; else { float a=fabsf(adf(v->yaw-f[m]-PI))*57.29578f; p=a<14?1000:a>=91&&a<104?1000:770; }
    for(int rb=4;rb<NB-4;rb++)for(int cx=32;cx<CW-32;cx+=4){ int yy=rb*BR+2; if(cv[yy][cx]!=m+1&&cv[yy][cx+1]!=m+1)continue; int L=cx-31,H=cx+32; float U_[3],c_[3]; for(int i=0;i<3;i++){ int c=col[i][rb+5][H]-col[i][rb+5][L]-col[i][rb-4][H]+col[i][rb-4][L]; c_[i]=c*KPX; U_[i]=tot[i]?c/(float)tot[i]*val(c*KPX):0; } float x=2*p+U_[m]+U_[0]+U_[1]+U_[2]; if(x>best){best=x;bi=m; AIMY=mid+(cx+.5f-CW/2)*AC; AIMP=tm+(rb*BR+2.5f-CH/2)*AC; if(out)for(int i=0;i<3;i++){out[i]=U_[i];out[4+i]=c_[i];out[7+i]=tot[i]*KPX;}} } }
  float vy=atan2f(s->at[0]-s->eye[0],s->at[2]-s->eye[2]); float a=fabsf(adf(f[bi]-vy)); if(a>.8f)best-=400*(a-.8f); best-=far; if(out)out[3]=bi; return best+fk(w); }
static int SPC[NF][3][24]; void spc(void){ for(int a=0;a<NF;a++)for(int p=0;p<3;p++)for(int k=0;k<24;k++){ int n=0; for(int r=0;r<64;r++)n+=__builtin_popcountll(SPR[a][p][k][r]); SPC[a][p][k]=n; } }
/* never below the real guess: nothing hidden */
static float bound(const W3*w){ const S*s=&w->c; float S_=0,mx=-1; for(int i=0;i<3;i++){ const Vx*v=&w->v[i]; if(v->st<0)return -9e3; float dx=v->x-s->pos[0],dz=v->z-s->pos[2],d=sqrtf(dx*dx+dz*dz)+1,f=atan2f(dx,dz),dy=v->y-70-s->pos[1],D2=d*d+dy*dy; int k=(int)(v->at/SDT[v->an]+.5f); if(k>=SNF[v->an])k=SNF[v->an]-1; int y=((int)floorf(adf(v->yaw-f)/TAU*24+.5f)+48)%24; float t=SPC[SB[v->an]+k][d>295?2:d>222?1:0][y]*16/(D2*AC*AC)*KPX*1.04f; float V=val(t),p; if(v->an==7)p=1000; else if(v->an>=4&&v->an<=6)p=800; else { float a=fabsf(adf(v->yaw-f-PI))*57.29578f; p=a<14?1000:a>=91&&a<104?1000:770; } S_+=V; if(2*p+V>mx)mx=2*p+V; } return S_+mx+fk(w); }
float guess(const W3*w,float*out){ return guess_(w,out,1); }

static int stp(const Course*C,W3*w,int b,int x,int y){ return wstep(C,w,b,x,y); }
/* one action. returns 0 if not thrown */
int doact(const Course*C,W3*w,const Act*a){ int h=a->r?0x10:0; for(int i=0;i<a->w;i++)stp(C,w,h,0,0); if(a->c){ stp(C,w,h|a->c,0,0); for(int i=0;i<15;i++)stp(C,w,h,0,0); } int g=0; while(w->c.thr>a->n&&g++<60)stp(C,w,h,0,0); for(int i=0;i<a->n;i++)stp(C,w,h,a->x,a->y); g=0; while(w->c.thr>0&&g++<60)stp(C,w,h,a->x,a->y); int r=stp(C,w,h|a->k,a->x,a->y); stp(C,w,h,0,0); return r==0xA3||r==0xA2; }
float TX=0,TZ=0; int RNDFREE=250; float QMAX=3.45f, QMIN=0; int TAIL=230;
/* wait for the photo: best guess over the next steps */
static float lk(const W3*w,int t){ const S*s=&w->c; float X=s->at[0]-s->eye[0],Y=s->at[1]-s->eye[1],Z=s->at[2]-s->eye[2]; float y=atan2f(X,Z),p=atan2f(Y,sqrtf(X*X+Z*Z)); float a=fabsf(adf(AIMY-y)),b=fabsf(AIMP-p),nd=18+(a>b?a:b)/.022f; return t<nd?25*(nd-t):0; }
float CURB=-1e9; int VIRT=0,VK=0,VJ=0,VT=0,VC=9,VGT=5,VGK=4; 
/* the last Pester Ball is free: whoever is in front is knocked over at the best moment */
static float tailv(const Course*C,const W3*w0,int*bt,W3*bw){ W3 w=*w0,z,sv; float b=-9e3; int bk=0,bj=0; 
  for(int t=0;t<260;t++){ float qq=w.c.blk+w.c.m; if(qq>QMAX||w.nrand>0)break; 
    if(t>=58&&t%VGT==0&&qq>=QMIN-.02f){ int j=0; for(int i=1;i<3;i++)if(w.v[i].pd<w.v[j].pd)j=i; if(VT){ int a=(j+1)%3,b_=(j+2)%3; if(w.v[a].pd>w.v[b_].pd){int q_=a;a=b_;b_=q_;} j=VT==1?a:b_; } float p=w.v[j].pd; int f=0; for(int i=0;i<3;i++)if(w.v[i].st==FLEE)f++; if(f>=1&&p<300)break; int s_=w.v[j].st;
      if(p<(VT?500:440)&&(s_==EAT||s_==APP||s_==IDLE)){ z=w; z.v[j].cmd=VC; for(int k=0;k<62;k++){ if(k>=14&&k%VGK==0){ float pn=(t+k)*.15f+(z.nrand>0?500*z.nrand:0); if(bound(&z)-pn>b){ float g=guess(&z,0)-pn; if(g>b){ b=g; *bt=t+k; bk=t; bj=j; sv=z; } } } if(z.c.blk+z.c.m>QMAX)break; stp(C,&z,0,0,0); } } }
    stp(C,&w,0,0,0); }
  if(b>-9e3){ VK=bk; VJ=bj; if(bw)*bw=sv; } return b; }
float vtail(const Course*C,const W3*w,int*bt,W3*bw){ GC=C; return tailv(C,w,bt,bw); }
int DOWN=0; static int dn(const W3*w){ if(!DOWN)return 1; for(int i=0;i<3;i++){int s=w->v[i].st; if(s==FALL||s==LIE||s==GETUP)return 1;} return 0; }
static float tail0(const Course*C,const W3*w0,int*bt,W3*bw){ W3 w=*w0,ws,sv; float b=-9e3; int bs=0,lt=0; ws=w; sv=w;
  for(int t=0;t<TAIL;t++){ if(w.c.blk+w.c.m>QMAX||!dn(&w))break; float pn=t*.15f+(w.nrand>0?500*w.nrand:0); if(t>=30&&t%6==0&&w.c.blk+w.c.m>=QMIN){ if(bound(&w)-pn>b){ float g=guess(&w,0)-pn; g-=lk(&w,t); if(g>b){b=g;*bt=t;sv=ws;bs=lt;if(bw)*bw=w;} } } if(t%6==0){ /* state 6 steps back */ } if(t%6==2){ ws=w; lt=t; } stp(C,&w,0,0,0); }
  if(b>CURB-200){ w=sv; int c=*bt; for(int t=bs;t<=c+4;t++){ if(dn(&w)&&t>=30&&t>=c-4&&t!=c&&!((t-c)&1)){ float pn=t*.15f+(w.nrand>0?500*w.nrand:0); float g=guess(&w,0)-pn; g-=lk(&w,t); if(g>b){b=g;*bt=t;if(bw)*bw=w;} } stp(C,&w,0,0,0); } } return b; }
static float tail(const Course*C,const W3*w0,int*bt,W3*bw){ return VIRT?tailv(C,w0,bt,bw):tail0(C,w0,bt,bw); }
int APPLE=0; static void rnd(Act*a){ a->c=U()<.12?(U()<.5?2:1):0; a->n=14+(int)(U()*40); a->x=(int)(U()*160)-80; a->y=(int)(U()*160)-80; a->k=APPLE||U()<.5?0x8000:0x4000; a->r=U()<.12; a->w=U()<.3?(int)(U()*60):0; }
static int cl(int v,int a,int b){ return v<a?a:v>b?b:v; }
static void mut(Act*a,float sz){ double u=U(); if(u<.62){ float s=2+30*sz*U(); a->x=cl(a->x+(int)lround(s*N01()),-80,80); a->y=cl(a->y+(int)lround(s*N01()),-80,80); if(U()<.3)a->n=cl(a->n+(int)lround(4*N01()),8,75); } else if(u<.72)a->n=cl(a->n+(int)lround((1+10*sz)*N01()),8,75); else if(u<.86)a->w=cl(a->w+(int)lround((2+25*sz)*N01()),0,150); else if(u<.9){ if(!APPLE)a->k^=0xC000; } else if(u<.93)a->r^=1; else rnd(a); }
float anneal(const Course*C,const W3*w0,int n0,Act*acts,int*na,double secs,unsigned long long seed,float T0,int*bt,int fixn,int*evals){ GC=C; rs=seed*2654435761ULL+88172645463325252ULL; for(int i=0;i<20;i++)U(); struct timespec q; clock_gettime(CLOCK_MONOTONIC,&q); double t0=q.tv_sec+q.tv_nsec*1e-9; W3*P=malloc(sizeof(W3)*(MA+1)),*Q=malloc(sizeof(W3)*(MA+1)); Act A[MA],B[MA],G[MA]; int n=*na,ng; float cur=-1e9,bst=-1e9; int bbt=0;
  P[0]=*w0; if(n==0){ n=n0; for(int i=0;i<n;i++)rnd(&A[i]); } else memcpy(A,acts,sizeof(Act)*n); for(int i=0;i<n;i++){ P[i+1]=P[i]; if(!doact(C,&P[i+1],&A[i])){} } int t=0; W3 b0; cur=tail(C,&P[n],&t,&b0); if(CBK){ float pn=t*.15f+(b0.nrand>0?500*b0.nrand:0); guess(&b0,0); cur=CBK(&b0,AIMY,AIMP)-pn+fk(&b0); } cur-=n*6; bst=cur; memcpy(G,A,sizeof A); ng=n; bbt=t; int ev=0; double f=0;
  for(;;){ if((ev++&63)==0){ clock_gettime(CLOCK_MONOTONIC,&q); f=(q.tv_sec+q.tv_nsec*1e-9-t0)/secs; if(f>=1)break; } float Te=T0*(1-f)*(1-f)+4; memcpy(B,A,sizeof A); int m=n,i0; double u=U(); if(!fixn&&u<.05&&n<MA){ i0=(int)(U()*(n+1)); for(int i=n;i>i0;i--)B[i]=B[i-1]; rnd(&B[i0]); m=n+1; } else if(!fixn&&u<.10&&n>2){ i0=(int)(U()*n); for(int i=i0;i<n-1;i++)B[i]=B[i+1]; m=n-1; } else { i0=(int)(n*sqrt(U())); if(i0>=n)i0=n-1; mut(&B[i0],1-f); if(U()<.15){ int j=(int)(U()*n); mut(&B[j],1-f); if(j<i0)i0=j; } }
    int ok=1; Q[i0]=P[i0]; for(int i=i0;i<m;i++){ Q[i+1]=Q[i]; if(!doact(C,&Q[i+1],&B[i])||Q[i+1].c.blk+Q[i+1].c.m>QMAX){ok=0;break;} } if(!ok)continue; CURB=cur; W3 bw; float g=tail(C,&Q[m],&t,&bw); if(CBK){ if(g<cur-60+m*6){ continue; } float pn=t*.15f+(bw.nrand>0?500*bw.nrand:0); guess(&bw,0); NREAL++; g=CBK(&bw,AIMY,AIMP)-pn+fk(&bw); } g-=m*6;
    if(g>=cur||U()<exp((g-cur)/Te)){ cur=g; memcpy(A,B,sizeof A); n=m; for(int i=i0;i<m;i++)P[i+1]=Q[i+1]; if(g>bst){ bst=g; memcpy(G,B,sizeof A); ng=m; bbt=t; } } }
  memcpy(acts,G,sizeof(Act)*ng); *na=ng; *bt=bbt; *evals=ev; free(P);free(Q); return bst; }

void setc(const Course*C){GC=C;}
