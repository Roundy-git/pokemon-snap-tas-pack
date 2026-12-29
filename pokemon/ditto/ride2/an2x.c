#include "ds.c"
#include <time.h>
typedef struct{ int c,n,x,y,k,r,w; } Act;
#define MA 20
static unsigned long long rs; static double U(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return (rs>>11)*(1.0/9007199254740992.0); }
static double N01(void){ return sqrt(-2*log(U()+1e-300))*cos(6.283185307*U()); }
static float adf(float a){ while(a>PI)a-=TAU; while(a<-PI)a+=TAU; return a; }
int MR=12; float NRP=40;
float AIMY,AIMP,BT=62.5f; int MODE=1; float QMAX=1.62f; int TAIL=700; int DN=0; typedef float (*CbT)(void*,float,float); static CbT CBK=0; void setcb(CbT f){CBK=f;} int NREAL=0;
static int stp(const Course*C,W3*w,int b,int x,int y){ return wstep(C,w,b,x,y); }
static void ct(const Course*C,W3*w,int h,int c){ stp(C,w,h|c,0,0); for(int i=0;i<16;i++)stp(C,w,h,0,0); }
/* r: bit 0 = R held; rest = extra view turns that hold the cart (same way as c, or left and right again without c) */
int doact(const Course*C,W3*w,const Act*a){ int h=a->r&1?0x10:0,e=a->r>>1; for(int i=0;i<a->w;i++)stp(C,w,h,0,0); if(a->c)for(int i=0;i<=e;i++)ct(C,w,h,a->c); else for(int i=0;i<e;i++){ ct(C,w,h,2); ct(C,w,h,1); } int g=0; while(w->c.thr>a->n&&g++<60)stp(C,w,h,0,0); for(int i=0;i<a->n;i++)stp(C,w,h,a->x,a->y); g=0; while(w->c.thr>0&&g++<60)stp(C,w,h,a->x,a->y); int r=stp(C,w,h|a->k,a->x,a->y); stp(C,w,h,0,0); return r==0xA3||r==0xA2; }
/* how far from the wanted picture: everybody at the tall frame, side by side. smaller is better, about points */
static const float FT[13]={.25f,.30f,.38f,.49f,.66f,.84f,.99f,.97f,.84f,.69f,.54f,.42f,.32f}, FY[13]={.97f,.93f,.78f,.69f,.754f,.905f,1.0f,.94f,.753f,.65f,.716f,.87f,.97f};

static float PR[24][48][48][2],PK[24][48]; static int PRL=0; int USEP=1; void loadpr(void){ FILE*f=fopen("/srv/dt/prof.bin","rb"); fread(PR,1,sizeof PR,f); fclose(f); f=fopen("/srv/dt/profk.bin","rb"); fread(PK,1,sizeof PK,f); fclose(f); PRL=1; }
static inline float ic3(float x){ float c=1-x*x*.5f+x*x*x*x/24; return 1/(c*c*c); }
static float dens(float a,float b){ /* integral of 1/cos^3 from a to b */ if(b<=a)return 0; float m=(a+b)/2,h=(b-a)/2; return h*(ic3(m-h*.57735f)+ic3(m+h*.57735f)); }
#define FH .352f
#define FV .264f
float VX=FH,VY=FV; float UV[3][2]; float KS=1; static __thread float W_[3][3000];
/* picture guess with outlines: columns of the photo, nearer bodies cover farther ones */
static float outl(const W3*w){ const S*s=&w->c; float ex=s->eye[0]-s->vel[0],ey=s->eye[1]-s->vel[1],ez=s->eye[2]-s->vel[2]; float a[3],r[3],sc[3],eb[3]; const float(*tb[3])[2]; float k[3]; int o[3]={0,1,2}; float sx=0,sz=0;
  for(int i=0;i<3;i++){ const Vx*v=&w->v[i]; if(v->st!=EAT||!v->ty)return -1; int t=(int)lroundf((v->at-60.4f)*5); if(t<0||t>23)return -1; float dx=v->x-ex,dz=v->z-ez; a[i]=atan2f(dx,dz); r[i]=sqrtf(dx*dx+dz*dz); if(r[i]<250)return -1; float y=wr2(v->yaw-a[i])/TAU*48; int j=(int)(y+.5f)%48; tb[i]=PR[t][j]; k[i]=PK[t][j]; sc[i]=450/r[i]; eb[i]=atan2f(v->y-ey,r[i]); sx+=sinf(a[i]); sz+=cosf(a[i]); }
  float md=atan2f(sx,sz); for(int i=0;i<3;i++)a[i]=adf(a[i]-md); for(int i=0;i<3;i++)for(int j=i+1;j<3;j++)if(r[o[j]]<r[o[i]]){int q=o[i];o[i]=o[j];o[j]=q;}
  float E0=atan2f(-272,450),best=-1; const float DX=.0075f; int NN=2*(int)(.9f/DX); static __thread float I[3][260][2];
  float mnx=9,mxx=-9; for(int i=0;i<3;i++){ for(int c=0;c<NN;c++){ float x=(c+.5f)*DX-.9f,u=((x-a[i])/sc[i]+.24f)/.01f; int q=(int)floorf(u); if(q<0||q>47||tb[i][q][1]<=tb[i][q][0]){I[i][c][0]=1;I[i][c][1]=0;continue;} I[i][c][0]=eb[i]+(tb[i][q][0]-E0)*sc[i]; I[i][c][1]=eb[i]+(tb[i][q][1]-E0)*sc[i]; if(x<mnx)mnx=x; if(x>mxx)mxx=x; } }
  float pt0=0; for(int i=0;i<3;i++){ float l=9,h=-9; for(int c=0;c<NN;c++)if(I[i][c][1]>I[i][c][0]){ if(I[i][c][0]<l)l=I[i][c][0]; if(I[i][c][1]>h)h=I[i][c][1]; } pt0+=(l+h)/6; }
  /* cells: who is seen there, direction of the cell */
  static __thread float X_[3][3000],Y_[3][3000],Z_[3][3000],Q_[3][3000]; int N_[3]={0,0,0}; const float DE=.02f; float ym=(mnx+mxx)/2; const float DXC=2*DX;
  for(int c=0;c+1<NN;c+=2){ float x=(c+1)*DX-.9f-ym; float sx_=sinf(x),cx_=cosf(x); float it[3][2]; int any=0; for(int i=0;i<3;i++){ it[i][0]=.5f*(I[i][c][0]+I[i][c+1][0]); it[i][1]=.5f*(I[i][c][1]+I[i][c+1][1]); float w_=(I[i][c][1]>I[i][c][0])+(I[i][c+1][1]>I[i][c+1][0]); if(w_<1.5f){ if(w_<.5f){it[i][0]=1;it[i][1]=0;} else { int q=I[i][c][1]>I[i][c][0]?c:c+1; it[i][0]=I[i][q][0]; it[i][1]=I[i][q][1]; } } if(it[i][1]>it[i][0])any=1; } if(!any)continue;
    for(int oi=0;oi<3;oi++){ int i=o[oi]; float lo=it[i][0],hi=it[i][1]; if(hi<=lo)continue; int e0=(int)floorf(lo/DE),e1=(int)floorf(hi/DE); for(int e=e0;e<=e1&&N_[i]<3000;e++){ float A=e*DE,B=A+DE; if(A<lo)A=lo; if(B>hi)B=hi; if(B<=A)continue; float cov=0; for(int oj=0;oj<oi;oj++){ int j=o[oj]; if(it[j][1]<=it[j][0])continue; float l=it[j][0]>A?it[j][0]:A,h=it[j][1]<B?it[j][1]:B; if(h>l&&(h-l)/(B-A)>cov)cov=(h-l)/(B-A); } float m=(A+B)/2,cm=cosf(m); int n=N_[i]++; X_[i][n]=cm*sx_*1; Y_[i][n]=sinf(m); Z_[i][n]=cm*cx_; Q_[i][n]=(1-cov); /* area weight in tot */ W_[i][n]=(B-A)*DXC*cm; } } }
  for(int yi=-3;yi<=3;yi++)for(int pi=-2;pi<=2;pi++){ float y=ym+yi*.02f,p=pt0+pi*.03f; float vis[3],tot[3]; float cy=cosf(yi*.02f),sy=sinf(yi*.02f),cp=cosf(p),sp=sinf(p);
    for(int i=0;i<3;i++){ float V=0,T0=0; const float*X=X_[i],*Y=Y_[i],*Z=Z_[i],*Q=Q_[i],*Wt=W_[i]; int n=N_[i]; for(int c=0;c<n;c++){ float xr=X[c]*cy-Z[c]*sy,zr=X[c]*sy+Z[c]*cy; float f=zr*cp+Y[c]*sp,u_=Y[c]*cp-zr*sp; float iq=1/f; float w_=Wt[c]*iq*iq*iq; T0+=w_; float xi=(VX-fabsf(xr*iq))*50+.5f,yi_=(VY-fabsf(u_*iq))*50+.5f; xi=xi<0?0:xi>1?1:xi; yi_=yi_<0?0:yi_>1?1:yi_; V+=w_*Q[c]*xi*yi_; } vis[i]=V;tot[i]=T0; }
    float u[3],T=0; for(int i=0;i<3;i++){ float kk=k[i]*KS; float v=vis[i]*kk,t=tot[i]*kk; float f=t>0?v/t:0; vis[i]=v;tot[i]=t; u[i]=v<4?0:f*(200+800*(v>768?768:v)/768); T+=u[i]; }
    for(int m=0;m<3;m++){ if(fabsf(a[m]-y)>.085f)continue; float g=T+u[m]+2300; if(g>best){best=g;AIMY=md+y;AIMP=p;for(int q=0;q<3;q++){UV[q][0]=vis[q];UV[q][1]=tot[q];}} } }
  return best; }
/* 6300 minus a quick guess of the score (sizes, overlap and crop from tables made with the simulated picture) */
float geo0(const W3*w,float*o){ const S*s=&w->c; float c=0,a[3],r[3],th=0,sx=0,sz=0,px[3],hw[3]; for(int i=0;i<3;i++){ const Vx*v=&w->v[i]; float dx=v->x-s->eye[0],dz=v->z-s->eye[2]; a[i]=atan2f(dx,dz); r[i]=sqrtf(dx*dx+dz*dz); th+=atan2f(v->y+118-s->eye[1],r[i])/3; sx+=sinf(a[i]); sz+=cosf(a[i]); float e=v->at-62.4f; e-=85*roundf(e/85); float f=.3f; if(!v->ty)c+=1500; else if(v->st!=EAT)c+=900; else { float t=e+62.4f-56; if(t>=0&&t<11.99f){ int k=(int)t; t-=k; f=FT[k]+(FT[k+1]-FT[k])*t; } else c+=100+15*(fabsf(e)-5.5f); }
    float y=wr2(v->yaw-a[i])/TAU*12; int k=(int)y; if(k>11)k=11; y-=k; float g=FY[k]+(FY[k+1]-FY[k])*y; float d=r[i]; if(d<395)c+=4*(395-d); if(d<200)d=200; px[i]=903*f*g*(450/d)*(450/d)*(1-.0016f*(s->eye[1]-v->y-290)); hw[i]=(.1f+.0714f*(g-.65f))*450/d; }
  float md=atan2f(sx,sz); for(int i=0;i<3;i++)a[i]=adf(a[i]-md); float hid[3]={0,0,0}; float mn=9,mx=-9; for(int i=0;i<3;i++){ if(a[i]<mn)mn=a[i]; if(a[i]>mx)mx=a[i]; for(int j=0;j<3;j++)if(j!=i){ float q=hw[i]+hw[j]-fabsf(a[i]-a[j]); if(q>0)hid[i]+=q*(r[i]>r[j]?2.1f:1.5f)*(q>.12f?1+6*(q-.12f):1); } if(hid[i]>1)hid[i]=1; }
  float best=-1e9; for(int m=0;m<3;m++)for(int k=-2;k<=2;k++){ float y=a[m]+k*.03f,S_=2300; for(int i=0;i<3;i++){ float x=fabsf(a[i]-y)+hw[i]-.375f; float cr=x<=0?0:x/(2*hw[i]); if(cr>1)cr=1; float vis=(1-cr)*(1-hid[i]),p=px[i]*vis; float u=p<4?0:vis*(200+800*(p>768?768:p)/768); S_+=u*(i==m?2:1); } if(S_>best){best=S_;AIMY=md+y;} }
  AIMP=th; if(mx-mn>.7f)c+=1200*(mx-mn-.7f); if(o){o[0]=r[0];o[1]=mx-mn;o[2]=(r[0]+r[1]+r[2])/3;} return 6300-best+c; }
float geo(const W3*w,float*o){ float c=geo0(w,o); if(!PRL)loadpr(); if(!USEP)return c; float y=AIMY,p=AIMP; if(c<420){ float g=outl(w); if(g>0)return 6300-g-50; AIMY=y;AIMP=p; } return c+(250); }
float gout(const W3*w){ if(!PRL)loadpr(); return outl(w); }
static float lk(const W3*w,int t){ const S*s=&w->c; float X=s->at[0]-s->eye[0],Y=s->at[1]-s->eye[1],Z=s->at[2]-s->eye[2]; float y=atan2f(X,Z),p=atan2f(Y,sqrtf(X*X+Z*Z)); float a=fabsf(adf(AIMY-y)),b=fabsf(AIMP-p); if(a>1.0f)a=fabsf(a-1.5708f)+.3f; float nd=30+(a>b?a:b)/.022f; return t<nd?25*(nd-t):0; }
/* tail: di steps with R held first */
static float tail(const Course*C,const W3*w0,int*di,int*bt,W3*bw){ W3 w=*w0; float b=-1e9; int d=*di;
  if(MODE==0){ int n=0; for(int t=0;t<130;t++){ int all=1; for(int i=0;i<3;i++)if(!w.v[i].ty)all=0; if(all){ *bt=t; if(bw)*bw=w; return -(w.step-w0->step)-w0->step-600*(w.c.blk+w.c.m)-NRP*w.nrand; } stp(C,&w,0,0,0); } for(int i=0;i<3;i++)n+=w.v[i].ty; *bt=130; if(bw)*bw=w; 
      return -4000+800*n-w.step; }
  int r0=w.nrand; for(int t=0;t<TAIL;t++){ if(w.c.blk+w.c.m>QMAX)break; if((w.c.t&1)&&t>=30&&t>=(d<0?(-d)/34*34:0)+36){ float g=-geo(&w,0)-NRP*w.nrand-t*.1f; if(g>b){ g-=lk(&w,t-(d<0?(-d)/34*34:0)); if(g>b){b=g;*bt=t;if(bw)*bw=w;} } } int k_=0; if(d<0){ int q=t%17; if(t<(-d)/34*34&&q==0)k_=(t/17)&1?1:2; } stp(C,&w,t<d?0x10:k_,0,0); } return b; }
static void rnd(Act*a){ a->c=U()<.2?(U()<.5?2:1):0; a->n=14+(int)(U()*40); a->x=(int)(U()*160)-80; a->y=(int)(U()*160)-80; a->k=MODE==0?0x4000:MODE==2&&U()<.35?0x4000:0x8000; a->r=(U()<.12)|(U()<.3?2*(1+(int)(U()*U()*MR)):0); a->w=U()<.3?(int)(U()*60):0; }
static int cl(int v,int a,int b){ return v<a?a:v>b?b:v; }
static void mut(Act*a,float sz){ double u=U(); if(u<.62){ float s=2+30*sz*U(); a->x=cl(a->x+(int)lround(s*N01()),-80,80); a->y=cl(a->y+(int)lround(s*N01()),-80,80); if(U()<.3)a->n=cl(a->n+(int)lround(4*N01()),8,75); } else if(u<.72)a->n=cl(a->n+(int)lround((1+10*sz)*N01()),8,75); else if(u<.87)a->w=cl(a->w+(int)lround((2+25*sz)*N01()),0,200); else if(u<.90)a->r^=1; else if(u<.94)a->r=(a->r&1)|(cl((a->r>>1)+(U()<.5?1:-1)*(1+(int)(U()*U()*4)),0,MR)<<1); else { int k=a->k; rnd(a); if(MODE!=2||U()<.8)a->k=k; } }
/* a[] of the first DN actions is kept as it is */
float anneal(const Course*C,const W3*w0,int n0,Act*acts,int*na,int*di,double secs,unsigned long long seed,float T0,int*bt,int fixn,int*evals){ rs=seed*2654435761ULL+88172645463325252ULL; for(int i=0;i<20;i++)U(); struct timespec q; clock_gettime(CLOCK_MONOTONIC,&q); double t0=q.tv_sec+q.tv_nsec*1e-9; W3*P=malloc(sizeof(W3)*(MA+1)),*Q=malloc(sizeof(W3)*(MA+1)); Act A[MA],B[MA],G[MA]; int n=*na,ng; float cur,bst; int bbt=0,d=*di,bd;
  P[0]=*w0; if(n==0){ n=n0; for(int i=0;i<n;i++)rnd(&A[i]); d=U()<.5?0:(int)(U()*150); } else memcpy(A,acts,sizeof(Act)*n); for(int i=0;i<n;i++){ P[i+1]=P[i]; doact(C,&P[i+1],&A[i]); } int t=0; W3 b0; cur=tail(C,&P[n],&d,&t,&b0); if(CBK){ geo(&b0,0); cur=CBK(&b0,AIMY,AIMP)-NRP*b0.nrand; } cur-=n*6; bst=cur; bd=d; memcpy(G,A,sizeof A); ng=n; bbt=t; int ev=0; double f=0;
  for(;;){ if((ev++&63)==0||CBK){ clock_gettime(CLOCK_MONOTONIC,&q); f=(q.tv_sec+q.tv_nsec*1e-9-t0)/secs; if(f>=1)break; } float Te=T0*(1-f)*(1-f)+4; memcpy(B,A,sizeof A); int m=n,i0,e=d; double u=U(); if(!fixn&&u<.05&&n<MA){ i0=(int)(U()*(n+1)); for(int i=n;i>i0;i--)B[i]=B[i-1]; rnd(&B[i0]); m=n+1; } else if(!fixn&&u<.10&&n>1){ i0=(int)(U()*n); for(int i=i0;i<n-1;i++)B[i]=B[i+1]; m=n-1; } else if(MODE&&u<.18){ i0=n; e=cl(d+(int)lround((U()<.2?120:30)*(1-f)*N01()+2*N01()),-600,300); } else { i0=(int)(n*sqrt(U())); if(i0>=n)i0=n-1; int w_=B[i0].w+B[i0].n+17*(B[i0].c?1+(B[i0].r>>1):2*(B[i0].r>>1)); mut(&B[i0],1-f); if(i0+1<m&&U()<.5){ int d_=w_-(B[i0].w+B[i0].n+17*(B[i0].c?1+(B[i0].r>>1):2*(B[i0].r>>1))); B[i0+1].w=cl(B[i0+1].w+d_,0,250); } if(U()<.15){ int j=(int)(U()*n); mut(&B[j],1-f); if(j<i0)i0=j; } }
    int ok=1; Q[i0]=P[i0]; for(int i=i0;i<m;i++){ Q[i+1]=Q[i]; if(!doact(C,&Q[i+1],&B[i])||Q[i+1].c.blk+Q[i+1].c.m>QMAX){ok=0;break;} } if(!ok)continue; W3 bw; float g=tail(C,&Q[m],&e,&t,&bw); if(CBK){ if(g<cur-T0*3-150)continue; geo(&bw,0); NREAL++; g=CBK(&bw,AIMY,AIMP)-NRP*bw.nrand; } g-=m*6;
    if(g>=cur||U()<exp((g-cur)/Te)){ cur=g; d=e; memcpy(A,B,sizeof A); n=m; for(int i=i0;i<m;i++)P[i+1]=Q[i+1]; if(g>bst){ bst=g; memcpy(G,B,sizeof A); ng=m; bbt=t; bd=d; } } }
  memcpy(acts,G,sizeof(Act)*ng); *na=ng; *bt=bbt; *di=bd; *evals=ev; free(P);free(Q); return bst; }
