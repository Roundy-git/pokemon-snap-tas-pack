#include <math.h>
#include <string.h>
#include <stdlib.h>
// model tris per state: float[nt][3][3] local coords (relative to dug pos, yaw removed)
#define W 64
#define H 48
typedef float V3[3];
static const V3 *MT[1024]; static int MS[1024]; static int MN; static const V3 *TT; static int TN; static const unsigned char *TC;
void setm(int s,const float*p,int n){MT[s]=(const V3*)p;MS[s]=n;MN=n;}
void sett(const float*p,int n,const unsigned char*c){TT=(const V3*)p;TN=n;TC=c;}
static double KD=0; void setk(double k){KD=k;}
static double EP=0,Q=0; void sete(double a,double q){EP=a;Q=q;}
static double TOL=0,DX=0,DY=0; void setoff(double a,double b){DX=a;DY=b;} void settol(double t){TOL=t;}
static double C15=3.7460603,C30=1.7325706,PN=.99999; void setc(double a,double b,double c){C15=a;C30=b;PN=c;}
static double QX=0,QY=0,FS=1,FS2=1,FW=1; void setfs(double a,double b,double c){FS=a;FS2=b;FW=c;} static int MX=0,MY=0; void setq(double a,double b,int c,int d,double f){QX=a;QY=b;MX=c;MY=d;}
static double snap(double v,double c,double q,int m){ if(m==0)return floor(v+q); if(m==1)return ceil(v-q); if(m==2)return c+trunc(v-c); return c+(v>c?ceil(v-c):floor(v-c)); }
static int TL=0;void settl(int v){TL=v;}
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
      if(cr>=0&&cov){ double z0=s[0][2]+dzdx*(DX-s[0][0])+dzdy*(cr+DY-s[0][1])+bias; float*q=zb+cr*W; for(unsigned long long c=cov;c;c&=c-1){int x=__builtin_ctzll(c); double z=z0+dzdx*x; if(z<q[x]) q[x]=z;} }
      cov=0; cr=py; if(r==r1) break;
    }
    double y=r*.25,a=1e9,b=-1e9;
    for(int i=0;i<3;i++){ int j=(i+1)%3; double y0=s[i][1],y1=s[j][1]; if(y0==y1) continue; int u=y0<y1?i:j,v=y0<y1?j:i; if(y>=s[u][1]&&y<s[v][1]){ double x=s[u][0]+(s[v][0]-s[u][0])*(y-s[u][1])/(s[v][1]-s[u][1]); if(x<a)a=x; if(x>b)b=x; } }
    if(b<=a) continue;
    if(TL&&!(cull&2)){ if(r&3)continue; int p=(int)ceil(a),q=(int)ceil(b)-1; if(p<0)p=0;if(q>W-1)q=W-1; if(q>=p)cov|=(q-p==63?~0ull:((1ull<<(q-p+1))-1))<<p; continue; }
    double o=(r&1)?.25:0; // samples at o+.5k
    int k0=(int)ceil((a-o-EP)*2),k1=(int)ceil((b-o+EP)*2)-1; if(k0<0)k0=0; if(k1>2*W-1)k1=2*W-1;
    if(k1>=k0){int p=k0>>1,q=k1>>1; cov|=(q-p==63?~0ull:((1ull<<(q-p+1))-1))<<p;}
  }
}
static void draw(const V3*t,int n,const unsigned char*cu,const double*R,const double*T,const double*E,const double*F,float*zb){
  // F: right,up,fwd(3x3) and scales sx,sy ; T: pos, R: cos,sin yaw
  double PM[12]; { double cot=F[9]>60?C15:C30, sx[3]={cot*.75,cot,1};
    for(int r=0;r<3;r++){ double t=0; for(int k=0;k<3;k++){ float v=(float)(F[3*r+k]*sx[r]*PN); t-=(double)(float)E[k]*(F[3*r+k]*sx[r]*PN); PM[4*r+k]=trunc(v*65536.)/65536; } PM[4*r+3]=trunc((float)t*65536.)/65536; } }
  for(int i=0;i<n;i++){ double c[4][3],s[3][3]; int nc=0;
    for(int k=0;k<3;k++){ const float*p=t[3*i+k]; double x=p[0],y=p[1],z=p[2]; if(R){ double X=x*R[0]+z*R[1],Z=-x*R[1]+z*R[0]; x=X+T[0];y+=T[1];z=Z+T[2]; }
       c[k][0]=(x*PM[0]+y*PM[1]+z*PM[2]+PM[3])*32/F[9]; c[k][1]=(x*PM[4]+y*PM[5]+z*PM[6]+PM[7])*24/F[10]; c[k][2]=x*PM[8]+y*PM[9]+z*PM[10]+PM[11]; }
    { double kx=F[9]/32,ky=F[10]/24; 
      if(c[0][2]<10&&c[1][2]<10&&c[2][2]<10)continue;
      if(c[0][2]<kx*c[0][0]&&c[1][2]<kx*c[1][0]&&c[2][2]<kx*c[2][0])continue;
      if(c[0][2]<-kx*c[0][0]&&c[1][2]<-kx*c[1][0]&&c[2][2]<-kx*c[2][0])continue;
      if(c[0][2]<ky*c[0][1]&&c[1][2]<ky*c[1][1]&&c[2][2]<ky*c[2][1])continue;
      if(c[0][2]<-ky*c[0][1]&&c[1][2]<-ky*c[1][1]&&c[2][2]<-ky*c[2][1])continue;
      if(!cu||(cu[i]&1)){ double*A=c[0],*B=c[1],*Q_=c[2]; double det=A[0]*(B[1]*Q_[2]-B[2]*Q_[1])-A[1]*(B[0]*Q_[2]-B[2]*Q_[0])+A[2]*(B[0]*Q_[1]-B[1]*Q_[0]); if(det<-1e-3*fabs(A[2]*B[2]*Q_[2])) continue; } }
    double poly[16][3],pp[16][3]; int m=3; memcpy(poly,c,72); double N=10;
    double kx=F[9]/32,ky=F[10]/24;
    for(int pl=0;pl<5&&m>=3;pl++){ int q=0;
      double dist[16]; int allin=1; for(int k=0;k<m;k++){ double*a=poly[k]; dist[k]= pl==0? a[2]-N : pl==1? a[2]-kx*a[0] : pl==2? a[2]+kx*a[0] : pl==3? a[2]-ky*a[1] : a[2]+ky*a[1]; if(dist[k]<0)allin=0; }
      if(allin) continue;
      for(int k=0;k<m;k++){ int j=(k+1)%m; double*a=poly[k],*b=poly[j]; if(dist[k]>=0) memcpy(pp[q++],a,24); if((dist[k]>=0)!=(dist[j]>=0)){ double f=dist[k]/(dist[k]-dist[j]); for(int z=0;z<3;z++) pp[q][z]=a[z]+f*(b[z]-a[z]); q++; } }
      m=q; memcpy(poly,pp,sizeof pp); }
    if(m<3) continue; double sc[16][3];
    for(int k=0;k<m;k++){ double d=poly[k][2]; double X=(32+(F[9]>60?FS:FW)*F[9]*poly[k][0]/d),Y=(24-(F[9]>60?FS2:FW)*F[10]*poly[k][1]/d); sc[k][0]=snap(X*4,32*4,QX,MX)/4; sc[k][1]=snap(Y*4,24*4,QY,MY)/4; sc[k][2]=(1/10.-1/d); }
    for(int k=1;k+1<m;k++){ memcpy(s[0],sc[0],24);memcpy(s[1],sc[k],24);memcpy(s[2],sc[k+1],24); tri(s,cu?cu[i]|2:1,zb); }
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
void eval2(const double*E,double yaw,double pit,int n,const int*st,const double*D,int*out,unsigned char*dbg){
  double cy=cos(yaw),sy=sin(yaw),cp=cos(pit),sp=sin(pit),R[4][2];
  double F[11]={-cy,0,sy, -sp*sy,cp,-sp*cy, cp*sy,sp,cp*cy,0,0};
  float zt[W*H],zp[4][W*H],zw[W*H];
  for(int i=0;i<n;i++){R[i][0]=cos(D[4*i+3]);R[i][1]=sin(D[4*i+3]);}
  double t15=tan(M_PI/12),t30=tan(M_PI/6); memset(out,0,5*n*sizeof(int));
  F[9]=F[10]=24/t30; double eps=EP; EP=0;
  for(int i=0;i<n;i++){ for(int k=0;k<W*H;k++)zw[k]=9; draw(MT[st[i]],MS[st[i]],0,R[i],D+4*i,E,F,zw); for(int y=0;y<H;y++)for(int x=0;x<W;x++) if(zw[y*W+x]<8){ out[5*i]++; if(x>=17&&x<=46&&y>=13&&y<=34) out[5*i+1]++; } }
  EP=eps; F[9]=F[10]=24/t15; for(int k=0;k<W*H;k++)zt[k]=9; draw(TT,TN,TC,0,0,E,F,zt);
  for(int i=0;i<n;i++){ for(int k=0;k<W*H;k++)zp[i][k]=9; draw(MT[st[i]],MS[st[i]],0,R[i],D+4*i,E,F,zp[i]); }
  for(int k=0;k<W*H;k++){ int b=-1; float z=zt[k]; for(int i=0;i<n;i++){ if(zp[i][k]<8) out[5*i+2]++; if(zp[i][k]<z-TOL){z=zp[i][k];b=i;} }
    if(b>=0) out[5*b+3]++; for(int i=0;i<n;i++) if(zp[i][k]<8){int x=k%W,y=k/W; if(x>=30&&x<=33&&y>=22&&y<=25) out[5*i+4]++;} if(dbg) dbg[k]=b+1; }
}
