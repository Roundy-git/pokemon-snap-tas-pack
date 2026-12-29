#include <math.h>
#include <string.h>
#include <stdlib.h>
// model tris per state: float[nt][3][3] local coords (relative to dug pos, yaw removed)
#define W 64
#define H 48
typedef float V3[3];
static const V3 *MT[1024]; static int MS[1024]; static int MN; static const V3 *TT; static int TN; static const unsigned char *TC,*MC[1024];
void setmc(int s,const unsigned char*c){MC[s]=c;}
void setm(int s,const float*p,int n){MT[s]=(const V3*)p;MS[s]=n;MN=n;}
void sett(const float*p,int n,const unsigned char*c){TT=(const V3*)p;TN=n;TC=c;}
static double KD=0; void setk(double k){KD=k;}
static double EP=0,Q=0; void sete(double a,double q){EP=a;Q=q;}
static double TOL=0,DX=0,DY=0; void setoff(double a,double b){DX=a;DY=b;} void settol(double t){TOL=t;}
typedef struct{double x,y,z,w;}C4;
static void tri(double(*s)[3],int cull,float*zb){
  double ar=(s[1][0]-s[0][0])*(s[2][1]-s[0][1])-(s[2][0]-s[0][0])*(s[1][1]-s[0][1]);
  if(ar==0) return; if((cull&1) && ar>0) return;
  double ymin=fmin(s[0][1],fmin(s[1][1],s[2][1])),ymax=fmax(s[0][1],fmax(s[1][1],s[2][1]));
  double xmin=fmin(s[0][0],fmin(s[1][0],s[2][0])),xmax=fmax(s[0][0],fmax(s[1][0],s[2][0]));
  if(ymax<=0||ymin>=H||xmax<=0||xmin>=W) return;
  double dzdx=((s[1][2]-s[0][2])*(s[2][1]-s[0][1])-(s[2][2]-s[0][2])*(s[1][1]-s[0][1]))/ar;
  double dzdy=((s[2][2]-s[0][2])*(s[1][0]-s[0][0])-(s[1][2]-s[0][2])*(s[2][0]-s[0][0]))/ar;
  double bias=cull&2? KD*(fabs(dzdx)+fabs(dzdy)):0;
  int r0=(int)ceil(fmax(0,ymin)*4),r1=(int)ceil(fmin(H,ymax)*4);
  unsigned long long m[1]; int cr=-1; unsigned long long cov=0;
  for(int r=r0;r<=r1;r++){
    int py=r>>2;
    if(r==r1||py!=cr){
      if(cr>=0&&cov){ for(int x=0;x<W;x++) if(cov>>x&1){ double z=s[0][2]+dzdx*(x+DX-s[0][0])+dzdy*(cr+DY-s[0][1])+bias; float*q=zb+cr*W+x; if(z<*q) *q=z; } }
      cov=0; cr=py; if(r==r1) break;
    }
    double y=r*.25,a=1e9,b=-1e9;
    for(int i=0;i<3;i++){ int j=(i+1)%3; double y0=s[i][1],y1=s[j][1]; if(y0==y1) continue; int u=y0<y1?i:j,v=y0<y1?j:i; if(y>=s[u][1]&&y<s[v][1]){ double x=s[u][0]+(s[v][0]-s[u][0])*(y-s[u][1])/(s[v][1]-s[u][1]); if(x<a)a=x; if(x>b)b=x; } }
    if(b<=a) continue;
    double o=(r&1)?.25:0; // samples at o+.5k
    int k0=(int)ceil((a-o-EP)*2),k1=(int)ceil((b-o+EP)*2)-1; if(k0<0)k0=0; if(k1>2*W-1)k1=2*W-1;
    for(int k=k0;k<=k1;k++) cov|=1ull<<(k>>1);
  }
}
static int FM=0;void setfast(int f){FM=f;}
static inline void trif(const double*a,const double*b,const double*c,double ar,int cull,float*zb){
  const double*v[3]={a,b,c};double y0=a[1],y1=a[1],x0=a[0],x1=a[0];for(int i=1;i<3;i++){if(v[i][1]<y0)y0=v[i][1];if(v[i][1]>y1)y1=v[i][1];if(v[i][0]<x0)x0=v[i][0];if(v[i][0]>x1)x1=v[i][0];}
  if(y1<=0||y0>=H||x1<=0||x0>=W)return;int r0=y0<0?0:(int)y0,r1=y1>=H?H-1:(int)y1;
  double ia=1/ar,dx=((b[2]-a[2])*(c[1]-a[1])-(c[2]-a[2])*(b[1]-a[1]))*ia,dy=((c[2]-a[2])*(b[0]-a[0])-(b[2]-a[2])*(c[0]-a[0]))*ia;
  for(int r=r0;r<=r1;r++){double lo=r-.12,hi=r+.87;if(y1<=r||y0>r+.75)continue;double A=1e9,B=-1e9;
    for(int i=0;i<3;i++){const double*p=v[i],*q=v[i==2?0:i+1];if(p[1]>=lo&&p[1]<=hi){if(p[0]<A)A=p[0];if(p[0]>B)B=p[0];}
      double d=q[1]-p[1];if(d!=0){double g=1/d,t=(lo-p[1])*g;if(t>0&&t<1){double x=p[0]+(q[0]-p[0])*t;if(x<A)A=x;if(x>B)B=x;}t=(hi-p[1])*g;if(t>0&&t<1){double x=p[0]+(q[0]-p[0])*t;if(x<A)A=x;if(x>B)B=x;}}}
    if(B<=A)continue;if(A<0)A=0;if(B>W-.01)B=W-.01;int k0=(int)(A+.25),k1=(int)B;double z=a[2]+dx*(k0-a[0])+dy*(r-a[1]);float*o=zb+r*W;for(int k=k0;k<=k1;k++,z+=dx)if(z<o[k])o[k]=z;}
}
static unsigned short *IX[1024];static float (*UV)[1];static V3*UQ[1024];static int UN[1024];
static void mkix(int s){int n=3*MS[s];IX[s]=malloc(n*2);UQ[s]=malloc(n*sizeof(V3));int u=0;for(int i=0;i<n;i++){const float*p=MT[s][i];int j;for(j=0;j<u;j++)if(!memcmp(UQ[s][j],p,12))break;if(j==u)memcpy(UQ[s][u++],p,12);IX[s][i]=j;}UN[s]=u;}
static void draw(const V3*t,int n,const unsigned char*cu,const double*R,const double*T,const double*E,const double*F,float*zb);
static void drawm(int m,const double*R,const double*T,const double*E,const double*F,float*zb){
  if(!IX[m])mkix(m);static __thread double sc[1600][3];const V3*u=UQ[m];int n=UN[m];
  for(int i=0;i<n;i++){double x=u[i][0]*R[0]+u[i][2]*R[1]+T[0]-E[0],y=u[i][1]+T[1]-E[1],z=-u[i][0]*R[1]+u[i][2]*R[0]+T[2]-E[2];double d=F[6]*x+F[7]*y+F[8]*z;if(d<12){draw(MT[m],MS[m],MC[m],R,T,E,F,zb);return;}
    double X=32+F[9]*(F[0]*x+F[1]*y+F[2]*z)/d,Y=24-F[10]*(F[3]*x+F[4]*y+F[5]*z)/d;X=fmax(-900,fmin(900,X));Y=fmax(-900,fmin(900,Y));sc[i][0]=floor(X*4+Q)/4;sc[i][1]=floor(Y*4+Q)/4;sc[i][2]=.1-1/d;}
  const unsigned short*ix=IX[m];const unsigned char*cu=MC[m];n=MS[m];
  for(int i=0;i<n;i++,ix+=3){double s[3][3];const double*a=sc[ix[0]],*b=sc[ix[1]],*c=sc[ix[2]];double ar=(b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1]);if(ar==0||((cu[i]&1)&&ar>0))continue;if(FM){trif(a,b,c,ar,0,zb);continue;}memcpy(s[0],a,24);memcpy(s[1],b,24);memcpy(s[2],c,24);tri(s,cu[i],zb);}
}
static void draw(const V3*t,int n,const unsigned char*cu,const double*R,const double*T,const double*E,const double*F,float*zb){
  // F: right,up,fwd(3x3) and scales sx,sy ; T: pos, R: cos,sin yaw
  for(int i=0;i<n;i++){ double c[4][3],s[3][3]; int nc=0;
    for(int k=0;k<3;k++){ const float*p=t[3*i+k]; double x=p[0],y=p[1],z=p[2]; if(R){ double X=x*R[0]+z*R[1],Z=-x*R[1]+z*R[0]; x=X+T[0];y+=T[1];z=Z+T[2]; }
      x-=E[0];y-=E[1];z-=E[2]; c[k][0]=F[0]*x+F[1]*y+F[2]*z; c[k][1]=F[3]*x+F[4]*y+F[5]*z; c[k][2]=F[6]*x+F[7]*y+F[8]*z; }
    double poly[8][3]; int m=0; double N=10;
    for(int k=0;k<3;k++){ double*a=c[k],*b=c[(k+1)%3]; int ia=a[2]>N,ib=b[2]>N; if(ia) memcpy(poly[m++],a,24); if(ia!=ib){ double f=(N-a[2])/(b[2]-a[2]); for(int q=0;q<3;q++) poly[m][q]=a[q]+f*(b[q]-a[q]); poly[m][2]=N; m++; } }
    if(m<3) continue; double sc[8][3];
    for(int k=0;k<m;k++){ double d=poly[k][2]; double X=(32+F[9]*poly[k][0]/d),Y=(24-F[10]*poly[k][1]/d); if(X<-900||X>900||Y<-900||Y>900){X=fmax(-900,fmin(900,X));Y=fmax(-900,fmin(900,Y));} sc[k][0]=floor(X*4+Q)/4; sc[k][1]=floor(Y*4+Q)/4; sc[k][2]=(1/10.-1/d); }
    for(int k=1;k+1<m;k++){ memcpy(s[0],sc[0],24);memcpy(s[1],sc[k],24);memcpy(s[2],sc[k+1],24); tri(s,cu?(R?cu[i]:cu[i]|2):0,zb); }
  }
}
// E eye, yaw,pit, st, dugs[3][4]=x,y,z,yaw ; out: per dug wide,cenw,px,clr,ctr
void eval(const double*E,double yaw,double pit,int st,const double*D,int*out,unsigned char*dbg){
  double cy=cos(yaw),sy=sin(yaw),cp=cos(pit),sp=sin(pit),R[3][2];
  double F[11]={-cy,0,sy, -sp*sy,cp,-sp*cy, cp*sy,sp,cp*cy,0,0};
  float zt[W*H],zp[3][W*H],zw[W*H];
  for(int i=0;i<3;i++){R[i][0]=cos(D[4*i+3]);R[i][1]=sin(D[4*i+3]);}
  double t15=tan(M_PI/12),t30=tan(M_PI/6);
  memset(out,0,15*sizeof(int));
  F[9]=F[10]=24/t30; double eps=EP; EP=0;
  for(int i=0;i<3;i++){ for(int k=0;k<W*H;k++)zw[k]=9; draw(MT[st],MN,0,R[i],D+4*i,E,F,zw); for(int y=0;y<H;y++)for(int x=0;x<W;x++) if(zw[y*W+x]<8){ out[5*i]++; if(x>=17&&x<=46&&y>=13&&y<=34) out[5*i+1]++; } }
  EP=eps; F[9]=F[10]=24/t15; for(int k=0;k<W*H;k++)zt[k]=9; draw(TT,TN,TC,0,0,E,F,zt);
  for(int i=0;i<3;i++){ for(int k=0;k<W*H;k++)zp[i][k]=9; draw(MT[st],MN,0,R[i],D+4*i,E,F,zp[i]); }
  for(int k=0;k<W*H;k++){ int b=-1; float z=zt[k]; for(int i=0;i<3;i++){ if(zp[i][k]<8) out[5*i+2]++; if(zp[i][k]<z-TOL){z=zp[i][k];b=i;} }
    if(b>=0){ out[5*b+3]++; } for(int i=0;i<3;i++) if(zp[i][k]<8){int x=k%W,y=k/W; if(x>=30&&x<=33&&y>=22&&y<=25) out[5*i+4]++;} if(dbg) dbg[k]=b+1+(zp[0][k]<8?16:0)+(zp[1][k]<8?32:0)+(zp[2][k]<8?64:0); }
}

// n mons, D[4*i]=x,y,z,yaw, st[i]; out 5 per mon
static float BB[1024][6];
static void bbx(int s){float*b=BB[s];for(int k=0;k<3;k++){b[k]=1e9;b[k+3]=-1e9;}for(int i=0;i<3*MS[s];i++)for(int k=0;k<3;k++){float v=MT[s][i][k];if(v<b[k])b[k]=v;if(v>b[k+3])b[k+3]=v;}}
/* is the whole model inside the narrow view */
static int inside(const double*d,int s,const double*E,const double*F,double sc){if(BB[s][0]==0&&BB[s][3]==0)bbx(s);double c=cos(d[3]),q=sin(d[3]);for(int m=0;m<8;m++){double x=BB[s][m&1?3:0],y=BB[s][m&2?4:1],z=BB[s][m&4?5:2];double X=x*c+z*q+d[0]-E[0],Y=y+d[1]-E[1],Z=-x*q+z*c+d[2]-E[2];double u=F[0]*X+F[1]*Y+F[2]*Z,v=F[3]*X+F[4]*Y+F[5]*Z,w=F[6]*X+F[7]*Y+F[8]*Z;if(w<12)return 0;if(fabs(sc*u/w)>31.5||fabs(sc*v/w)>23.5)return 0;}return 1;}
void eval2(const double*E,double yaw,double pit,int n,const int*st,const double*D,int*out,unsigned char*dbg){
  double cy=cos(yaw),sy=sin(yaw),cp=cos(pit),sp=sin(pit),R[6][2];
  double F[11]={-cy,0,sy, -sp*sy,cp,-sp*cy, cp*sy,sp,cp*cy,0,0};
  float zt[W*H],zp[6][W*H],zw[W*H];
  for(int i=0;i<n;i++){R[i][0]=cos(D[4*i+3]);R[i][1]=sin(D[4*i+3]);}
  double t15=tan(M_PI/12),t30=tan(M_PI/6); memset(out,0,5*n*sizeof(int));
  F[9]=F[10]=24/t30; double eps=EP; EP=0;
  for(int i=0;i<n;i++){ if(inside(D+4*i,st[i],E,F,24/t15)){out[5*i]=out[5*i+1]=1;continue;} for(int k=0;k<W*H;k++)zw[k]=9; drawm(st[i],R[i],D+4*i,E,F,zw); for(int y=0;y<H;y++)for(int x=0;x<W;x++) if(zw[y*W+x]<8){ out[5*i]++; if(x>=17&&x<=46&&y>=13&&y<=34) out[5*i+1]++; } }
  EP=eps; F[9]=F[10]=24/t15; for(int k=0;k<W*H;k++)zt[k]=9; draw(TT,TN,TC,0,0,E,F,zt);
  for(int i=0;i<n;i++){ for(int k=0;k<W*H;k++)zp[i][k]=9; drawm(st[i],R[i],D+4*i,E,F,zp[i]); }
  for(int k=0;k<W*H;k++){ int b=-1; float z=zt[k]; for(int i=0;i<n;i++){ if(zp[i][k]<8) out[5*i+2]++; if(zp[i][k]<z-TOL){z=zp[i][k];b=i;} }
    if(b>=0) out[5*b+3]++; for(int i=0;i<n;i++) if(zp[i][k]<8){int x=k%W,y=k/W; if(x>=30&&x<=33&&y>=22&&y<=25) out[5*i+4]++;} if(dbg) dbg[k]=b+1; }
}
