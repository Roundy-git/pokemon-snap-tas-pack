/* Pokemon Snap photo scorer: draws triangles into 64x48 N64 depth buffers with the
   console's coverage and depth rules, so pixel counts match the game. */
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <stdlib.h>
typedef uint16_t u16; typedef int64_t i64; typedef uint8_t u8;
#define W 64
#define H 48
typedef struct{ u16 z[W*H]; u8 hz[W*H]; } ZB;    /* z word + 2 hidden bits */
typedef struct{ double x,y,z,w,s,t,a; } CV;
typedef struct{ int flags,zmode,tex; float alpha,f[4]; } Mode; /* flags 1 cull back 2 cull front 4 zcmp 8 zupd 16 cvg*alpha 32 AA 64 alpha compare */
static u16 comt[0x40000]; static int dect[0x4000]; static u8 cvn[256],cvx[256],cvy[256]; static int ini;
double CR=1,PN=5; void setcr(double c,double p){CR=c;PN=p;}  int RND=0; double XO=0,YO=0;
void setopt(int r,double xo,double yo){RND=r;XO=xo;YO=yo;}
static void init(void){ static const int sh[8]={6,5,4,3,2,1,0,0},ad[8]={0,0x20000,0x30000,0x38000,0x3c000,0x3e000,0x3f000,0x3f800};
  for(int i=0;i<0x4000;i++) dect[i]=((i&0x7ff)<<sh[i>>11])+ad[i>>11];
  for(int z=0;z<0x40000;z++){ int e=0; while(e<7&&z>=ad[e+1])e++; comt[z]=(e<<13)|((((z-ad[e])>>sh[e])&0x7ff)<<2); }
  for(int m=0;m<256;m++){ cvn[m]=__builtin_popcount(m); int r[4]={(m>>4)&0xa,(m>>4)&5,m&0xa,m&5}; int y; for(y=0;y<4&&!r[y];y++); if(y==4)y=0; int x=0; if(r[y]){ while(!(r[y]&(8>>x)))x++; } cvx[m]=x; cvy[m]=y; }
  ini=1; }
static inline int ndz(int s){ if(s&0xc000)return 0x8000; if(!(s&0xffff))return 1; if(s==1)return 3; return 2<<(31-__builtin_clz(s)); }
static inline int dzc(int v){ return ((v&0xff00)?8:0)|((v&0xf0f0)?4:0)|((v&0xcccc)?2:0)|((v&0xaaaa)?1:0); }
static inline int sx(i64 v){ return (int)v; }
typedef struct{ const u8*al; int w,h; int cs,ct,ms,mt,ss,st; float us,ut; int uls,ult; } Tex;
#define FX(d) ((int)floor(d))
/* one screen triangle: x,y in quarter pixels, z in 16.16 RDP units */
static void tri(const int*x,const int*y,const double*z,const double*iw,const double*ss,const double*tt,const double*aa,const Mode*m,const Tex*tx,ZB*zb,u8*cv){
  int o[3]={0,1,2},q; if(y[o[1]]<y[o[0]]){q=o[0];o[0]=o[1];o[1]=q;} if(y[o[2]]<y[o[1]]){q=o[1];o[1]=o[2];o[2]=q;} if(y[o[1]]<y[o[0]]){q=o[0];o[0]=o[1];o[1]=q;}
  int a=o[0],b=o[1],c=o[2],yh=y[a],ym=y[b],yl=y[c]; if(yl==yh)return;
  double hx=(x[c]-x[a])/4.,hy=(yl-yh)/4.,mx=(x[b]-x[a])/4.,my=(ym-yh)/4.,lx=(x[c]-x[b])/4.,ly=(yl-ym)/4.;
  double cr=mx*hy-hx*my; if(cr==0)return; int flip=cr>0;
  double dxh=hx/hy,dxm=my?mx/my:0,dxl=ly?lx/ly:0;
  double hz=z[c]-z[a],mz=z[b]-z[a]; double dzx=(mz*hy-hz*my)/cr,dzy=(hz*mx-mz*hx)/cr; if(fabs(dzx)>2147483000.)dzx=copysign(2147483000.,dzx); if(fabs(dzy)>2147483000.)dzy=copysign(2147483000.,dzy);
  double dze=dzy+dxh*dzx; double fr=(yh&3)/4.;
  int DXH=FX(dxh*65536),DXM=FX(dxm*65536),DXL=FX(dxl*65536);
  int XH=(x[a]<<14)-FX(fr*DXH),XM=(x[a]<<14)-FX(fr*DXM),XL=x[b]<<14;
  int DZX=FX(dzx),DZY=FX(dzy); i64 DZE=(i64)floor(dze); int Z=(int)(i64)floor(z[a]-fr*dze); if(DZE>2147483647LL)DZE=2147483647LL; if(DZE<-2147483647LL)DZE=-2147483647LL;
  int p=(DZY>>16)&0xffff,q2=(DZX>>16)&0xffff; p=(p&0x8000)?(~p&0x7fff):p; q2=(q2&0x8000)?(~q2&0x7fff):q2; int dzp=ndz((p+q2)&0xffff),dze_=dzc(dzp);
  int cdz=DZX>>10,cdy=DZY>>10; int xl=XM&~1,xr=XH&~1,il=(DXM>>2)&~1,ir=(DXH>>2)&~1;
  int off=!((DXH<0)^flip); int zd=0; if(off){ int e=(int)DZE&~0x1ff,yy=DZY&~0x1ff; zd=e-(e>>2)-yy+(yy>>2);} int zxh=(DZX>>8)&~1; int ld=off?3:0;
  int lim=yl<H*4?yl:H*4; int hl=yh>0?yh:0; int far=lim|3; int mj[4],mn[4],inv[4]; int usx=0,zs=0; unsigned zc=Z;
  int tex=tx&&tx->al; double s0=0,sdx=0,sdy=0,t0=0,tdx=0,tdy=0,w0=0,wdx=0,wdy=0,al0=0,adx=0,ady=0;
  if(m->flags&(16|64)){ double k; 
#define GR(v,v0,vx,vy) { double h=v[c]-v[a],mm=v[b]-v[a]; vx=(mm*hy-h*my)/cr; vy=(h*mx-mm*hx)/cr; v0=v[a]; }
    double sw[3],tw[3]; for(int i=0;i<3;i++){sw[i]=ss[i]*iw[i];tw[i]=tt[i]*iw[i];} GR(sw,s0,sdx,sdy) GR(tw,t0,tdx,tdy) GR(iw,w0,wdx,wdy) GR(aa,al0,adx,ady) (void)k; }
  for(int k=yh&~3;k<=far;k++){
    if(k==ym){xl=XL&~1;il=(DXL>>2)&~1;}
    int sp=k&3;
    if(k>=(hl&~3)){
      int R=xr,L=xl; 
#define CLP(v) ({ int r=((v)>>13)&~1; r|=(((v)>>1)&0x1fff)>0; if((v)<0)r=0; if(r>=W*8)r=W*8; r; })
      mj[sp]=CLP(R); mn[sp]=CLP(L); int iv=k<hl||k>=lim; iv|=flip?((L>>14)<(R>>14)):((R>>14)<(L>>14)); inv[sp]=iv;
      if(sp==ld){ usx=xr>>16; int xf=(xr>>8)&0xff; zs=(((int)zc&~0x1ff)+zd-(int)((unsigned)xf*(unsigned)zxh))&~0x3ff; }
      if(sp==3){ int st=4095,en=0,any=0; int ov=1,un=1; for(int i=0;i<4;i++){ ov&=mj[i]>=W*8&&mn[i]>=W*8; un&=mj[i]<=0&&mn[i]<=0; }
        for(int i=0;i<4;i++) if(!inv[i]){ any=1; int A=mj[i]>>3,B=mn[i]>>3; if(A<st)st=A; if(B<st)st=B; if(A>en)en=A; if(B>en)en=B; }
        if(any&&!ov&&!un){ if(en>W-1)en=W-1; int j=k>>2;
          for(int X=st;X<=en;X++){ int msk=0;
            for(int i=0;i<4;i++) if(!inv[i]){ int lo=flip?mj[i]:mn[i],hi=flip?mn[i]:mj[i]; int f=0xa>>(i&1),v=f; int lp=lo>>3,hp=hi>>3;
              if(X<lp||X>hp) v=0; else { if(X==lp) v&=0xf>>(((lo&7)+1)>>1); if(X==hp) v&=0xf0>>(((hi&7)+1)>>1); }
              msk|=v<<((i<2)?4:0); }
            if(!msk) continue; int cvg=cvn[msk]; int id=j*W+X;
            int zz=(int)((unsigned)zs+(unsigned)DZX*(unsigned)(X-usx)); int sz=(zz>>10); sz=(sz<<10)>>10; 
            sz=cvg==8?sz>>3:((sz*4)+cvx[msk]*cdz+cvy[msk]*cdy)>>5;
            switch((sz&0x60000)>>17){case 2:sz=0x3ffff;break;case 3:sz=0;break;default:sz&=0x3ffff;}
            if(m->flags&(16|64)){ double ex=X-x[a]/4.+cvx[msk]*.25,ey=j-y[a]/4.+cvy[msk]*.25; double al=al0+adx*ex+ady*ey; if(al<0)al=0;if(al>1)al=1; double tv=0;
              if(tex){ ex=X-x[a]/4.; ey=j-y[a]/4.; double iw_=w0+wdx*ex+wdy*ey; double s=(s0+sdx*ex+sdy*ey)/iw_,t=(t0+tdx*ex+tdy*ey)/iw_; 
                 extern double texa(const Tex*,double,double); tv=texa(tx,s,t); }
              al=m->f[0]+m->f[1]*tv+(m->f[2]+m->f[3]*tv)*al; if(al<0)al=0;if(al>1)al=1;
              int A=(int)(al*255+.5); if(m->flags&16){ int A1=A+(A>>7); cvg=(A1*cvg+4)>>8; if(!cvg)continue; } if((m->flags&64)&&A<m->alpha)continue; }
            int mc=cv[id],ovf=(mc+cvg)&8,wen=1,farther=1;
            if(m->flags&4){ int zv=zb->z[id],oz=dect[zv>>2],rd=((zv&3)<<2)|zb->hz[id],dm=1<<rd,pf=zv>>13,fc=0;
              if(pf<3){ if(dm!=0x8000){ int mo=16>>pf; dm<<=1; if(dm<mo)dm=mo; } else {fc=1;dm=0xffff;} }
              int dn=dzp|dm; dn=(1<<(31-__builtin_clz(dn)))<<3; farther=fc||sz+dn>=oz; int inf=sz<oz,nr=fc||sz-dn<=oz,mx_=oz==0x3ffff;
              switch(m->zmode){ case 0: case 1: wen=mx_||(ovf?inf:nr); break; case 2: wen=inf||mx_; break; default: wen=farther&&nr&&!mx_; } }
            if(!wen)continue;
            int bl=!ovf&&(m->flags&32)&&farther; int fcv;
            if(m->flags&128) fcv=(cvg+mc)&7; else { fcv=bl?cvg+mc:cvg-1; if(fcv&8)fcv=7; else fcv&=7; }
            cv[id]=fcv;
            if(m->flags&8){ zb->z[id]=comt[sz]|(dze_>>2); zb->hz[id]=dze_&3; }
          } } }
    }
    if(sp==3) zc+=(unsigned)(int)DZE;
    xl+=il; xr+=ir;
  }
}
static inline int wrp(int v,int m,int mir,int cl,int hi){ if(cl){ if(v<0)v=0; if(v>hi)v=hi; } if(m){ int n=1<<m; if(mir&&(v&n))v=~v; v&=n-1; } return v; }
double texa(const Tex*t,double s,double u){ /* bilinear alpha */
  s=s*t->us-t->uls/4.; u=u*t->ut-t->ult/4.; double fs=floor(s),fu=floor(u),a=s-fs,b=u-fu; int S=(int)fs,U=(int)fu; 
#define TX(p,q) ({ int i=wrp(p,t->ms,t->cs&1,(t->cs&2)||!t->ms,t->ss),j=wrp(q,t->mt,t->ct&1,(t->ct&2)||!t->mt,t->st); if(i>=t->w)i=t->w-1; if(j>=t->h)j=t->h-1; if(i<0)i=0; if(j<0)j=0; t->al[j*t->w+i]/255.; })
  if(a+b<1) return TX(S,U)+a*(TX(S+1,U)-TX(S,U))+b*(TX(S,U+1)-TX(S,U)); return TX(S+1,U+1)+(1-a)*(TX(S,U+1)-TX(S+1,U+1))+(1-b)*(TX(S+1,U)-TX(S+1,U+1)); }
static void mulm(const i64*a,const i64*b,i64*r){ for(int i=0;i<4;i++)for(int j=0;j<4;j++){ i64 s=0; for(int k=0;k<4;k++){ i64 x=a[i*4+k],y=b[k*4+j]; s+=(((x&0xffff)*(y&0xffff))>>16)+(x&0xffff)*(y>>16)+(x>>16)*(y&0xffff)+(((x>>16)*(y>>16))<<16); } r[i*4+j]=s; } }
static CV lerp(CV a,CV b,double t){ CV r; double*p=(double*)&a,*q=(double*)&b,*o=(double*)&r; for(int i=0;i<7;i++)o[i]=p[i]+(q[i]-p[i])*t; return r; }
static double dst(const CV*v,int k){ switch(k){case 0:return v->w*CR+v->x;case 1:return v->w*CR-v->x;case 2:return v->w*CR+v->y;case 3:return v->w*CR-v->y;case 4:return v->w+v->z;default:return v->w-v->z;} }
static inline double snap(double v){ return RND==0?floor(v):RND==1?floor(v+.5):trunc(v); }
/* draw triangles t0..t1. verts: mat,x,y,z,s,t,alpha */
static __thread CV*C; static __thread int*vk,*mk,vcap,mcap,ep=1; static __thread u8*oc; static __thread i64(*M)[16];   /* vertices already turned to clip space in this view (ep) */
static void draw(const int*mats,int nm,const int*P,const int*verts,int nv,const int*tris,int t0,int t1,const Mode*modes,const Tex*texs,ZB*zb,u8*cv){
  if(!ini)init(); if(nv>vcap||nm>mcap){ vcap=nv+20000;mcap=nm+500; C=realloc(C,sizeof(CV)*vcap); vk=realloc(vk,4*vcap); oc=realloc(oc,vcap); M=realloc(M,128*mcap); mk=realloc(mk,4*mcap); memset(vk,0,4*vcap); memset(mk,0,4*mcap); }
  i64 p[16]; for(int i=0;i<16;i++)p[i]=P[i];
  for(int t=t0;t<t1;t++){ const int*T=tris+t*4; const Mode*m=modes+T[3]; CV pl[2][12]; int n=3; int all=63,anyc=0;
    for(int i=0;i<3;i++){ int v=T[i]; const int*V=verts+v*7; if(vk[v]!=ep){ int q=V[0]; if(mk[q]!=ep){ i64 a[16]; for(int k=0;k<16;k++)a[k]=mats[q*16+k]; mulm(a,p,M[q]); mk[q]=ep; }
        i64*mm=M[q]; double r[4]; for(int k=0;k<4;k++) r[k]=(double)(V[1]*mm[k]+V[2]*mm[4+k]+V[3]*mm[8+k]+mm[12+k])/65536.; C[v]=(CV){r[0],r[1],r[2],r[3],V[4]/32.,V[5]/32.,V[6]/255.}; int c=0; for(int k=0;k<6;k++) if(dst(&C[v],k)<0)c|=1<<k; oc[v]=c; vk[v]=ep; }
      pl[0][i]=C[v]; all&=oc[v]; anyc|=oc[v]; }
    if(all) continue; int cur=0;
    if(anyc) for(int k=0;k<5&&n;k++) if(anyc&(1<<k)){ int o=0; CV*A=pl[cur],*B=pl[cur^1]; for(int i=0;i<n;i++){ CV*u=&A[i],*w=&A[(i+1)%n]; double du=dst(u,k),dw=dst(w,k); if(du>=0)B[o++]=*u; if((du>=0)!=(dw>=0)) B[o++]=lerp(*u,*w,du/(du-dw)); } n=o; cur^=1; }
    if(n<3) continue;
    int x[12],y[12]; double z[12],iw[12],s[12],tt[12],a[12]; for(int i=0;i<n;i++){ CV*c=&pl[cur][i]; double wn=floor(c->w*65536*PN/65536.)/65536.*65536./PN; double w=wn>1e-9?1/wn:1e9; x[i]=(int)snap(c->x*w*128+128+XO); y[i]=(int)snap(-c->y*w*96+96+YO); z[i]=floor((c->z*w*511+511)*32*65536); iw[i]=w; s[i]=c->s; tt[i]=c->t; a[i]=c->a; }
    for(int i=1;i<n-1;i++){ int X[3]={x[0],x[i],x[i+1]},Y[3]={y[0],y[i],y[i+1]}; i64 cr=(i64)(X[1]-X[0])*(Y[2]-Y[0])-(i64)(X[2]-X[0])*(Y[1]-Y[0]); if(!cr)continue; if(cr>0&&(m->flags&1))continue; if(cr<0&&(m->flags&2))continue;
      double Z[3]={z[0],z[i],z[i+1]},I[3]={iw[0],iw[i],iw[i+1]},S[3]={s[0],s[i],s[i+1]},U[3]={tt[0],tt[i],tt[i+1]},A[3]={a[0],a[i],a[i+1]}; tri(X,Y,Z,I,S,U,A,m,m->tex>=0?texs+m->tex:0,zb,cv); } }
}
void drawv(const int*mats,int nm,const int*P,const int*verts,int nv,const int*tris,int t0,int t1,const Mode*modes,const Tex*texs,ZB*zb,u8*cv){ ep++; draw(mats,nm,P,verts,nv,tris,t0,t1,modes,texs,zb,cv); }
void clearz(ZB*z){ for(int i=0;i<W*H;i++){z->z[i]=0xfffc;z->hz[i]=0;} }
#include "sintab.h"
#pragma GCC push_options
#pragma GCC optimize ("no-fast-math","fp-contract=off")
static inline i64 fx32(float v){ return (int)(v*65536.0f); }
/* camera matrix exactly as the game builds it (32-bit floats, then 16.16, then the RSP product) */
void camera(const float*e,const float*a,float fovy,int*P){ int NS=sizeof(sSinTable)/2-1; float f=fovy*0.008726646f; int A=(int)(f*651.8986f)&0xfff; float s=sSinTable[A&NS]; if(A&0x800)s=-s; A+=0x400; float c=sSinTable[A&NS]; if(A&0x800)c=-c; float cot=c/s,n=10,fr=25600,asp=4.0f/3.0f;
  float m[4][4]={{cot/asp,0,0,0},{0,cot,0,0},{0,0,(n+fr)/(n-fr),-1},{0,0,(2.0f*n*fr)/(n-fr),0}};
  float xl=a[0]-e[0],yl=a[1]-e[1],zl=a[2]-e[2],len=-1.0f/sqrtf(xl*xl+yl*yl+zl*zl); xl*=len;yl*=len;zl*=len; float xr=1.0f*zl-0*yl,yr=0*xl-0*zl,zr=0*yl-1.0f*xl; len=1.0f/sqrtf(xr*xr+yr*yr+zr*zr); xr*=len;yr*=len;zr*=len;
  float xu=yl*zr-zl*yr,yu=zl*xr-xl*zr,zu=xl*yr-yl*xr; len=1.0f/sqrtf(xu*xu+yu*yu+zu*zu); xu*=len;yu*=len;zu*=len;
  float v[4][4]={{xr,xu,xl,0},{yr,yu,yl,0},{zr,zu,zl,0},{-(e[0]*xr+e[1]*yr+e[2]*zr),-(e[0]*xu+e[1]*yu+e[2]*zu),-(e[0]*xl+e[1]*yl+e[2]*zl),1}};
  i64 A_[16],B_[16],R[16]; for(int i=0;i<16;i++){A_[i]=fx32(((float*)v)[i]);B_[i]=fx32(((float*)m)[i]);} mulm(A_,B_,R); for(int i=0;i<16;i++)P[i]=R[i]; }
#pragma GCC pop_options
#include "scoretab.h"
typedef struct{ int n,lock; int id[12],pose[12],spec[12],rid[12]; float yaw[12]; } Meta;
typedef struct{ int total,focus,idx,size,part,special,posepts,framed,same,nsame; int wide[12],wctr[12],px[12],clr[12],ctr[12],tot[12]; } Res;
/* counts from a wide view and a normal view -> the game's score (all steps as in score.c) */
static float interp(float v,float a,float b,float c,float d){ return (d-c)*(v-a)/(b-a)+c; }
#define R10(f) ((int)(u16)((f)/10.0f)*10)
static void same(Res*r,const Meta*m,int i,int id){ int q=m->id[i]; if(id==90||id==603){ if(q!=90&&q!=603)return; } else if(id!=q)return; int v=r->clr[i]; if(v>768)v=768; if(v>=4&&r->tot[i]>0){ int s=R10(interp(v,4,768,.2f,1)*1000.f+5.f); float p=(float)r->clr[i]/(float)r->tot[i]; if(p>1)p=1; int b=R10(p*s+5.f); r->same+=b; r->total+=b; r->nsame++; } }
static void calc(Res*r,const Meta*m,const float*e,const float*a,int k){ r->total=0; r->idx=k; int id=m->id[k]; r->focus=id==603?90:id; if(m->spec[k]<0){r->focus=500;return;} if(m->spec[k]>0){ r->special=score_SpecialBonuses[m->spec[k]]; r->total+=r->special; }
  int v=r->clr[k]; if(v>768)v=768; if(v<4)return; float vs=interp(v,4,768,.2f,1); r->size=R10(vs*1000.f+5.f); if(r->tot[k]<=0)return; float p=(float)r->clr[k]/(float)r->tot[k]; if(p>1)p=1; r->part=(int)(p*10000.f+.5f); p=r->part/10000.f; r->total+=R10(p*(float)r->size+5.f);
  if(vs<.245f||p<.6f)return; if(m->pose[k]>0) r->posepts=score_PoseBonuses[m->pose[k]]; else { float f=m->yaw[k]-atan2f(e[0]-a[0],e[2]-a[2]); const float PI=3.1415926535897931f,T=6.2831853071795862f; while(f>PI)f-=T; while(f<-PI)f+=T; if(f<0)f=-f; int q=id==603?90:id; q=q>0&&q<=151?D_800AE4E4[q-1]:0; int c=(int)(f*180.f/PI/15.f); r->posepts=D_800AE6E4[D_800AE744[q]][c>11?11:c]; }
  r->total+=r->posepts; if(r->posepts<200)return; if(r->ctr[k]){ r->framed=1; r->total*=2; for(int i=0;i<m->n;i++) if(i!=k) same(r,m,i,id); } }
void judge(Res*r,const Meta*m,const float*e,const float*a){ for(int i=0;i<m->n;i++) r->tot[i]=r->wctr[i]?r->wide[i]*r->px[i]/r->wctr[i]:r->wide[i]*4;
  r->total=r->focus=r->size=r->part=r->special=r->posepts=r->framed=r->same=r->nsame=0; r->idx=-1;
  if(m->lock&&r->clr[0]>=12&&r->tot[0]>0&&(float)r->clr[0]/r->tot[0]>=.05f){ calc(r,m,e,a,0); return; }
  int bs[4]={-1,-1,-1,-1},bi[4]={-1,-1,-1,-1}; for(int i=0;i<m->n;i++){ int v=r->clr[i]; if(v<12||!r->tot[i])continue; float f=(float)v/r->tot[i]; if(f<.2f)continue; int c=((m->rid[i]>151&&m->rid[i]!=603)||f<.65f)?(r->ctr[i]?1:3):(r->ctr[i]?0:2); if(bs[c]<v){bs[c]=v;bi[c]=i;} }
  for(int c=0;c<4;c++) if(bi[c]>=0){ calc(r,m,e,a,bi[c]); return; } }
/* the game locks the Pokemon "in focus" (red dot) as the main one (pokemon_detect.c): the last one, in drawing order, that changes at least
   32 of the middle 8x8 screen pixels when it is drawn. FOCUS=0 turns this off; FOCN = the counts of the last picture */
int FOCUS=1; __thread int FOCN[12];
/* whole photo. seg: rows (kind,t0,t1): kind -1 into the shared buffer, k>=0 Pokemon k */
void photo(const int*mats,int nm,const int*verts,int nv,const int*tris,const int*seg,int ns,const Mode*modes,const Tex*texs,const float*eye,const float*at,const Meta*meta,Res*r,ZB*out){
  memset(r,0,sizeof*r); static __thread ZB Z,O[12],B[12]; static __thread u8 cv[W*H];
  for(int view=0;view<2;view++){ int P[16]; camera(eye,at,view?30:60,P); ep++; clearz(&Z); memset(cv,7,sizeof cv); for(int k=0;k<12;k++)clearz(O+k);
    for(int i=0;i<ns;i++){ const int*s=seg+3*i; if(s[0]<0) draw(mats,nm,P,verts,nv,tris,s[1],s[2],modes,texs,&Z,cv); else { int k=s[0]; if(view)B[k]=Z; draw(mats,nm,P,verts,nv,tris,s[1],s[2],modes,texs,O+k,cv); if(view)draw(mats,nm,P,verts,nv,tris,s[1],s[2],modes,texs,&Z,cv); } }
    for(int k=0;k<meta->n;k++) for(int i=0;i<W*H;i++) if(O[k].z[i]!=0xfffc){ int x=i%W,y=i/W; if(!view){ r->wide[k]++; if(x>=17&&x<=46&&y>=13&&y<=34)r->wctr[k]++; } else { r->px[k]++; if(x>=30&&x<=33&&y>=22&&y<=25)r->ctr[k]++; if(O[k].z[i]==Z.z[i]&&B[k].z[i]!=Z.z[i])r->clr[k]++; } } }
  if(out){ out[0]=Z; for(int k=0;k<12;k++){out[1+k]=O[k];out[13+k]=B[k];} }
  judge(r,meta,eye,at); }
/* ---- fast version: same rules, but Pokemon first (cheap upper bound), then only the scenery that can cover them ---- */
typedef struct{ int t0,t1; float x,y,z,r; } Chunk;
int chunks(const int*mats,const int*verts,const int*tris,int t0,int t1,int sz,Chunk*c){ int n=0; for(int a=t0;a<t1;a+=sz){ int b=a+sz<t1?a+sz:t1; double lo[3]={1e9,1e9,1e9},hi[3]={-1e9,-1e9,-1e9}; for(int t=a;t<b;t++)for(int i=0;i<3;i++){ const int*V=verts+7*tris[4*t+i],*M=mats+16*V[0]; for(int k=0;k<3;k++){ double q=(V[1]*(double)M[k]+V[2]*(double)M[4+k]+V[3]*(double)M[8+k]+M[12+k])/65536.; if(q<lo[k])lo[k]=q; if(q>hi[k])hi[k]=q; } }
    c[n].t0=a;c[n].t1=b;c[n].x=(lo[0]+hi[0])/2;c[n].y=(lo[1]+hi[1])/2;c[n].z=(lo[2]+hi[2])/2; c[n].r=sqrt((hi[0]-lo[0])*(hi[0]-lo[0])+(hi[1]-lo[1])*(hi[1]-lo[1])+(hi[2]-lo[2])*(hi[2]-lo[2]))/2+1; n++; } return n; }
/* is the sphere possibly inside pixel box bx (x0,y0,x1,y1) and nearer than wfar? */
static int see(const Chunk*c,const float*pl){ for(int k=0;k<5;k++) if(pl[4*k]*c->x+pl[4*k+1]*c->y+pl[4*k+2]*c->z+pl[4*k+3]<-c->r) return 0; return 1; }
static void planes(const int*P,double x0,double y0,double x1,double y1,double wfar,float*pl){ /* rows of P: clip = v*P. left: x>=nx0*w ... */
  double nx0=x0/32-1,nx1=x1/32-1,ny0=1-y1/24,ny1=1-y0/24; for(int k=0;k<5;k++){ double v[4]; for(int i=0;i<4;i++){ double X=P[4*i]/65536.,Y=P[4*i+1]/65536.,Wc=P[4*i+3]/65536.; v[i]=k==0?X-nx0*Wc:k==1?nx1*Wc-X:k==2?Y-ny0*Wc:k==3?ny1*Wc-Y:(i==3?wfar:0)-Wc; } double n=sqrt(v[0]*v[0]+v[1]*v[1]+v[2]*v[2]); for(int i=0;i<4;i++)pl[4*k+i]=v[i]/n; } }
long NFULL=0,NCUT=0;
/* cut: stop after the upper bound when it is <= cut (result.total is then the bound, idx=-2). seg as in photo(); segment 0 must be the terrain, described by chunks */
void photof(const int*mats,int nm,const int*verts,int nv,const int*tris,const int*seg,int ns,const Mode*modes,const Tex*texs,const Chunk*ch,int nc,const float*eye,const float*at,const Meta*meta,int cut,Res*r){
  memset(r,0,sizeof*r); static __thread ZB Z,O[12],B; static __thread u8 cv[W*H],oc_[12][W*H]; int P[16],P2[16]; camera(eye,at,60,P2); camera(eye,at,30,P);
  int bx[4]={W,H,-1,-1}; int n=meta->n;
  ep++; for(int i=0;i<ns;i++) if(seg[3*i]>=0){ int k=seg[3*i]; clearz(&B); memset(cv,7,sizeof cv); draw(mats,nm,P2,verts,nv,tris,seg[3*i+1],seg[3*i+2],modes,texs,&B,cv);
      for(int q=0;q<W*H;q++) if(B.z[q]!=0xfffc){ int x=q%W,y=q/W; r->wide[k]++; if(x>=17&&x<=46&&y>=13&&y<=34)r->wctr[k]++; } }
  ep++; for(int i=0;i<ns;i++) if(seg[3*i]>=0){ int k=seg[3*i]; clearz(O+k); if(!r->wide[k]) continue; memset(cv,7,sizeof cv); draw(mats,nm,P,verts,nv,tris,seg[3*i+1],seg[3*i+2],modes,texs,O+k,cv); memcpy(oc_[k],cv,sizeof cv);
      for(int q=0;q<W*H;q++) if(O[k].z[q]!=0xfffc){ int x=q%W,y=q/W; r->px[k]++; if(x>=30&&x<=33&&y>=22&&y<=25)r->ctr[k]++; if(x<bx[0])bx[0]=x; if(x>bx[2])bx[2]=x; if(y<bx[1])bx[1]=y; if(y>bx[3])bx[3]=y; } }
  for(int k=0;k<n;k++)r->clr[k]=r->px[k]; judge(r,meta,eye,at); if(FOCUS&&!meta->lock){ int bt=r->total; for(int k=0;k<n;k++) if(r->ctr[k]&&r->clr[k]>=12&&r->tot[k]>0){ calc(r,meta,eye,at,k); if(r->total>bt)bt=r->total; r->special=r->posepts=r->framed=r->same=r->nsame=0; } r->total=bt; } if(r->total<=cut||bx[2]<0){ r->idx=-2; __sync_fetch_and_add(&NCUT,1); return; }
  __sync_fetch_and_add(&NFULL,1); for(int k=0;k<n;k++)r->clr[k]=0;
  clearz(&Z); memset(cv,7,sizeof cv); float pl[20]; planes(P,bx[0]-.5,bx[1]-.5,bx[2]+1.5,bx[3]+1.5,26000,pl);
  for(int c=0;c<nc;c++) if(see(ch+c,pl)) draw(mats,nm,P,verts,nv,tris,ch[c].t0,ch[c].t1,modes,texs,&Z,cv);
  static __thread u16 bef[12][W*H];
  for(int i=1;i<ns;i++){ int k=seg[3*i]; if(k>=0){ memcpy(bef[k],Z.z,sizeof Z.z); if(!r->px[k])continue; for(int q=0;q<W*H;q++) if(O[k].z[q]!=0xfffc)cv[q]=oc_[k][q]; } draw(mats,nm,P,verts,nv,tris,seg[3*i+1],seg[3*i+2],modes,texs,&Z,cv); }
  for(int k=0;k<n;k++) if(r->px[k]) for(int q=0;q<W*H;q++) if(O[k].z[q]!=0xfffc&&O[k].z[q]==Z.z[q]&&bef[k][q]!=Z.z[q]) r->clr[k]++;
  int fk=-1; if(FOCUS&&!meta->lock){ int P3[16],any=0; camera(eye,at,6.1334f,P3); memset(FOCN,0,sizeof FOCN); for(int k=0;k<n;k++)any|=r->ctr[k]; if(any){
    clearz(&Z); memset(cv,7,sizeof cv); planes(P3,27.5,19.5,36.5,28.5,26000,pl); for(int c=0;c<nc;c++) if(see(ch+c,pl)) draw(mats,nm,P3,verts,nv,tris,ch[c].t0,ch[c].t1,modes,texs,&Z,cv);
    for(int i=1;i<ns;i++){ int k=seg[3*i]; if(k>=0&&!r->ctr[k])continue; if(k>=0)memcpy(B.z,Z.z,sizeof Z.z); draw(mats,nm,P3,verts,nv,tris,seg[3*i+1],seg[3*i+2],modes,texs,&Z,cv);
      if(k>=0){ for(int y=20;y<28;y++)for(int x=28;x<36;x++)FOCN[k]+=B.z[y*W+x]!=Z.z[y*W+x]; if(FOCN[k]>=32)fk=k; } } } }
  if(fk>=0&&r->clr[fk]>=12&&r->tot[fk]>0&&(float)r->clr[fk]/r->tot[fk]>=.05f){ calc(r,meta,eye,at,fk); return; }
  judge(r,meta,eye,at); }
