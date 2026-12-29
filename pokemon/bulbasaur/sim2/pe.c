#include <stdint.h>
#include <string.h>
#include <math.h>
#include <stdlib.h>
/* quick photo of up to 4 Bulbasaurs, no scenery: 64x48 with quarter pixel rows, own simple raster; canvas is wider so the whole body counts */
#define NM 12
#define CW 160
#define CH 112
#define OX 48
#define OY 32
static float PB[12][360][NM][16]; static char PH_[12][360]; static float (*Vx)[3]; static int*Vm,(*Tr)[4],nv1,nt1,mo_[NM+1];
void pe_mesh(const int*v,int nv,const int*t,int nt,const int*cull){ nv1=nv;nt1=nt; Vx=malloc(12*nv);Vm=malloc(4*nv);Tr=malloc(16*nt); for(int i=0;i<nv;i++){Vm[i]=v[7*i];for(int k=0;k<3;k++)Vx[i][k]=v[7*i+1+k];} for(int i=0;i<nt;i++){for(int k=0;k<3;k++)Tr[i][k]=t[4*i+k];Tr[i][3]=cull[i];} }
void pe_pose(int a,int t,const int*m){ for(int k=0;k<NM;k++)for(int j=0;j<16;j++)PB[a][t][k][j]=m[16*k+j]/65536.f; PH_[a][t]=1; }
int pe_has(int a,int t){ return a>=0&&t>=0&&t<360&&PH_[a][t]; }
typedef struct{ float x,y,z,yaw; int a,t; } Mn;
float EPS=.08f; void pe_eps(float e){EPS=e;}
static __thread float ZZ[CH][CW]; static __thread int ZS[CH][CW],SS[4][CH][CW]; static __thread u_int8_t OW[CH][CW]; static __thread int id=0;
/* o: total, idx, clr[4], tot[4] */
float pe_eval(const float*eye,float yaw,float pit,int n,const Mn*mo,int*o){
  float cp=cosf(pit),sp=sinf(pit),cy=cosf(yaw),sy=sinf(yaw); float F[3]={cp*sy,sp,cp*cy},R[3]={-cy,0,sy},Up[3]={-sp*sy,cp,-sp*cy}; const float S=24/0.26794919f; int tot[4]={0},clr[4]={0},ctr[4]={0}; float X[600],Y[600],Q[600]; ++id;
  for(int k=0;k<n;k++){ const Mn*b=mo+k; float yq=((int)(b->yaw*651.8986f))/651.8986f,c=cosf(yq),s=sinf(yq); float T[NM][3][4]; float dx=b->x-eye[0],dy=b->y-eye[1],dz=b->z-eye[2];
    for(int q=0;q<NM;q++){ const float*m=PB[b->a][b->t][q]; float W_[4][3]; for(int r=0;r<4;r++){ W_[r][0]=m[4*r]*c+m[4*r+2]*s; W_[r][1]=m[4*r+1]; W_[r][2]=-m[4*r]*s+m[4*r+2]*c; } W_[3][0]+=dx;W_[3][1]+=dy;W_[3][2]+=dz;
      for(int r=0;r<4;r++){ T[q][0][r]=S*(W_[r][0]*R[0]+W_[r][2]*R[2]); T[q][1][r]=S*(W_[r][0]*Up[0]+W_[r][1]*Up[1]+W_[r][2]*Up[2]); T[q][2][r]=W_[r][0]*F[0]+W_[r][1]*F[1]+W_[r][2]*F[2]; } }
    int bad=0; for(int i=0;i<nv1;i++){ const float*v=Vx[i]; float(*t)[4]=T[Vm[i]]; float d=t[2][0]*v[0]+t[2][1]*v[1]+t[2][2]*v[2]+t[2][3]; if(d<20){bad=1;d=20;} Q[i]=1/d; X[i]=32+OX+(t[0][0]*v[0]+t[0][1]*v[1]+t[0][2]*v[2]+t[0][3])*Q[i]; Y[i]=24+OY-(t[1][0]*v[0]+t[1][1]*v[1]+t[1][2]*v[2]+t[1][3])*Q[i]; }
    if(bad)continue;
    for(int i=0;i<nt1;i++){ const int*t=Tr[i]; float x0=X[t[0]],x1=X[t[1]],x2=X[t[2]],y0=Y[t[0]],y1=Y[t[1]],y2=Y[t[2]]; float ar=(x1-x0)*(y2-y0)-(x2-x0)*(y1-y0); if(ar==0||(t[3]&1)&&ar>0||(t[3]&2)&&ar<0)continue;
      float ya=fminf(y0,fminf(y1,y2)),yb=fmaxf(y0,fmaxf(y1,y2)); int r0=(int)ceilf(ya*4),r1=(int)ceilf(yb*4)-1; if(r0<0)r0=0; if(r1>=CH*4)r1=CH*4-1; if(r1<r0)continue; float q0=Q[t[0]],q1=Q[t[1]],q2=Q[t[2]]; float ia=1/ar,gx=((q1-q0)*(y2-y0)-(q2-q0)*(y1-y0))*ia,gy=((q2-q0)*(x1-x0)-(q1-q0)*(x2-x0))*ia;
      float xs[3]={x0,x1,x2},ys[3]={y0,y1,y2}; int lo=9999,hi=-1;
      for(int r=r0;r<=r1;r++){ float y=r*.25f,a=1e9,b_=-1e9; for(int e=0;e<3;e++){ int f=e==2?0:e+1; float u=ys[e],w=ys[f]; if((u<=y)!=(w<=y)){ float x=xs[e]+(xs[f]-xs[e])*(y-u)/(w-u); if(x<a)a=x; if(x>b_)b_=x; } }
        if(b_>a){ float of=(r&1)?.25f:0; int A=(int)ceilf((a-of-EPS)*2),B_=(int)ceilf((b_-of+EPS)*2)-1; if(B_>=A){ A>>=1;B_>>=1; if(A<lo)lo=A; if(B_>hi)hi=B_; } }
        if((r&3)==3||r==r1){ int py=r>>2; if(lo<0)lo=0; if(hi>=CW)hi=CW-1; float z=q0+gx*(lo-x0)+gy*(py-y0); for(int px=lo;px<=hi;px++,z+=gx){ if(SS[k][py][px]!=id){SS[k][py][px]=id;tot[k]++;} if(ZS[py][px]!=id||z>ZZ[py][px]){ZS[py][px]=id;ZZ[py][px]=z;OW[py][px]=k;} } lo=9999;hi=-1; } } } }
  for(int y=OY;y<OY+48;y++)for(int x=OX;x<OX+64;x++)if(ZS[y][x]==id){ int k=OW[y][x]; clr[k]++; } for(int y=OY+22;y<=OY+25;y++)for(int x=OX+30;x<=OX+33;x++)for(int k=0;k<n;k++)if(SS[k][y][x]==id)ctr[k]++;
  int ix=-1,bv=0; float f[4],p[4]; for(int k=0;k<n;k++){ p[k]=tot[k]?(float)clr[k]/tot[k]:0; f[k]=clr[k]>=4?200+800*(fminf(clr[k],768)-4)/764:0; if(mo[k].a==9&&ctr[k]&&p[k]>.65f&&clr[k]>bv){bv=clr[k];ix=k;} }
  for(int k=0;k<n;k++)if(ix>=0&&k!=ix&&ctr[k]&&p[k]>.65f&&clr[k]>bv)ix=-1; float s=0; for(int k=0;k<n;k++)s+=f[k]*p[k]; if(ix>=0)s+=f[ix]*p[ix]+2400; if(o){o[0]=s;o[1]=ix;for(int k=0;k<4;k++){o[2+k]=clr[k];o[6+k]=tot[k];}} return s; }
/* ---- silhouettes for a very quick guess ---- */
#define NY 48
#define REF 455.f
static int SI[10][360]; static uint64_t (*SM)[48]; static unsigned short*SC; static int nsp=0; float B0[10][360][3];
int sp_build(void){ int n=0; for(int a=0;a<10;a++)for(int t=0;t<360;t++){SI[a][t]=-1; if(PH_[a][t]){SI[a][t]=n++;for(int k=0;k<3;k++);}} SM=calloc(n*NY,384); SC=calloc(n*NY,2); nsp=n;
  for(int a=0;a<10;a++)for(int t=0;t<360;t++)if(SI[a][t]>=0){ for(int k=0;k<3;k++)B0[a][t][k]=PB[a][t][0][12+k]; float*b=B0[a][t]; for(int y=0;y<NY;y++){ float yw=y*6.2831853f/NY,c=cosf(yw),s=sinf(yw); Mn m={-(b[0]*c+b[2]*s),-b[1],REF-(-b[0]*s+b[2]*c),yw,a,t}; float e[3]={0,0,0}; int o[10]; pe_eval(e,0,0,1,&m,o); int id_=SI[a][t]*NY+y; SC[id_]=o[6]; for(int r=0;r<48;r++){uint64_t w=0; for(int x=0;x<64;x++)if(ZS[OY+r][OX+x]==id)w|=1ull<<x; SM[id_][r]=w;} } }
  /* fill missing times with the nearest one */ for(int a=0;a<10;a++){ int L[10]={120,320,50,80,80,80,70,20,142,176}; int S0[360],n_=0; memcpy(S0,SI[a],sizeof S0); for(int t=0;t<=L[a];t++)if(S0[t]<0){ int b=-1; for(int d=1;d<360&&b<0;d++){ if(t-d>=0&&S0[t-d]>=0)b=t-d; else if(t+d<360&&S0[t+d]>=0)b=t+d; } if(b>=0){SI[a][t]=S0[b];memcpy(B0[a][t],B0[a][b],12);} } } return n; }
static const int LNN[10]={120,320,50,80,80,80,70,20,142,176};
/* quick score; finds the aim itself. mons: x,y,z,yaw,a,t. out: yaw,pit */
float sp_score(const float*eye,int n,const Mn*mo,float*oy,float*op,int*om){
  float d[4],a[4],e[4]; int id_[4],o[4]={0,1,2,3}; float sx=0,sz=0; for(int i=0;i<n;i++){ const Mn*m=mo+i; int t=m->t; if(t>=LNN[m->a])t=LNN[m->a]-1; if(SI[m->a][t]<0)return 0; const float*b=B0[m->a][t]; float c=cosf(m->yaw),s=sinf(m->yaw),X=m->x+b[0]*c+b[2]*s-eye[0],Z=m->z-b[0]*s+b[2]*c-eye[2],Y=m->y+b[1]-eye[1]; float h=hypotf(X,Z); if(h<230||hypotf(m->x-eye[0],m->z-eye[2])<215)return 0; if(h>900)return 0; a[i]=atan2f(X,Z); d[i]=hypotf(h,Y); e[i]=Y/h; sx+=X/h; sz+=Z/h; float rel=m->yaw-a[i]; int k=(int)floorf(rel/6.2831853f*NY+.5f)%NY; if(k<0)k+=NY; id_[i]=SI[m->a][t]*NY+k; }
  float md=atan2f(sx,sz),lo=9,hi=-9; for(int i=0;i<n;i++){ a[i]=remainderf(a[i]-md,6.2831853f); if(a[i]<lo)lo=a[i]; if(a[i]>hi)hi=a[i]; } if(hi-lo>.95f)return 0; for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(d[o[j]]<d[o[i]]){int t=o[i];o[i]=o[j];o[j]=t;}
  /* one big canvas (128x96) in the middle of the group, then slide the 64x48 window over it */
  float pm=0; for(int i=0;i<n;i++)pm+=e[i]/n; const float FF=89.57f; static __thread signed char cv[96][128]; memset(cv,-1,sizeof cv); for(int q=0;q<n;q++){ int i=o[q]; float cx=63.5f-FF*tanf(a[i]),cy=47.5f-FF*(e[i]-pm),r=d[i]/REF,ir=1/r; int x0=(int)floorf(cx-32*ir),x1=(int)ceilf(cx+32*ir),y0=(int)floorf(cy-24*ir),y1=(int)ceilf(cy+24*ir); if(x0<0)x0=0;if(x1>127)x1=127;if(y0<0)y0=0;if(y1>95)y1=95; const uint64_t*R=SM[id_[i]]; float lx=31.5f+.5f-cx*r; for(int y=y0;y<=y1;y++){ int sy=(int)floorf(23.5f+(y-cy)*r+.5f); if(sy<0||sy>47)continue; uint64_t w=R[sy]; if(!w)continue; for(int x=x0;x<=x1;x++){ int s=(int)floorf(x*r+lx); if(s>=0&&s<64&&(w>>s&1)&&cv[y][x]<0)cv[y][x]=i; } } }
  /* summed counts per Pokemon */ static __thread short I[4][97][129]; for(int k=0;k<n;k++){ for(int x=0;x<=128;x++)I[k][0][x]=0; for(int y=0;y<96;y++){ int s=0; I[k][y+1][0]=0; for(int x=0;x<128;x++){ s+=cv[y][x]==k; I[k][y+1][x+1]=I[k][y][x+1]+s; } } }
  float tot[4]; for(int k=0;k<n;k++)tot[k]=SC[id_[k]]/((d[k]/REF)*(d[k]/REF)); float best=0; int bx=32,by=24,bm=-1; for(int st=4;st;st>>=1){ int X0=st==4?0:bx-st,X1=st==4?64:bx+st,Y0=st==4?0:by-st,Y1=st==4?48:by+st; for(int y=Y0;y<=Y1;y+=st)for(int x=X0;x<=X1;x+=st){ if(x<0||y<0||x>64||y>48)continue; float s=0,mx=0; int mi=-1,mc=0; for(int k=0;k<n;k++){
#define BXS(K,xa,ya,xb,yb) (I[K][yb][xb]-I[K][ya][xb]-I[K][yb][xa]+I[K][ya][xa])
        int c=BXS(k,x,y,x+64,y+48); if(c<4)continue; float p=c/tot[k]; if(p>1)p=1; float g=(200+800*((c>768?768:c)-4)/764.f)*p; s+=g; int ce=BXS(k,x+29,y+21,x+35,y+27); if(ce>=6&&p>.62f&&c>mc){ mc=c; if(mo[k].a==9){mi=k;mx=g+2400;} else {mi=-1;mx=0;} } } if(s+mx>best){best=s+mx;bx=x;by=y;bm=mi;} } }
  if(oy){ *oy=md-atanf((bx-32)/FF); *op=atanf(pm-(by-24)/FF); if(om)*om=bm; } return best; }
