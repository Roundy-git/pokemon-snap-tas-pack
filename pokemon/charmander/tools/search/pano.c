#include <math.h>
#include <string.h>
#include <stdlib.h>
#define PW 224
#define PH 144
#define FO 89.5669
typedef float V3[3];
static const V3*MT[1024];static int MS[1024];static const V3*TT;static int TN;static const unsigned char*TC;
void setm(int s,const float*p,int n){MT[s]=(const V3*)p;MS[s]=n;}
void sett(const float*p,int n,const unsigned char*c){TT=(const V3*)p;TN=n;TC=c;}
static __thread float Z0[PH][PW],ZM[PH][PW];static __thread signed char ID[PH][PW];static __thread int IC[6][PH+1][PW+1],IU[6][PH+1][PW+1];static __thread unsigned char MK[PH][PW];
static void tri(const double s[3][3],float(*zb)[PW]){double ar=(s[1][0]-s[0][0])*(s[2][1]-s[0][1])-(s[2][0]-s[0][0])*(s[1][1]-s[0][1]);if(ar==0)return;
 double ymin=fmin(s[0][1],fmin(s[1][1],s[2][1])),ymax=fmax(s[0][1],fmax(s[1][1],s[2][1])),xmin=fmin(s[0][0],fmin(s[1][0],s[2][0])),xmax=fmax(s[0][0],fmax(s[1][0],s[2][0]));if(ymax<=0||ymin>=PH||xmax<=0||xmin>=PW)return;
 double zx=((s[1][2]-s[0][2])*(s[2][1]-s[0][1])-(s[2][2]-s[0][2])*(s[1][1]-s[0][1]))/ar,zy=((s[2][2]-s[0][2])*(s[1][0]-s[0][0])-(s[1][2]-s[0][2])*(s[2][0]-s[0][0]))/ar;
 int r0=ceil(fmax(0,ymin)*4),r1=ceil(fmin(PH,ymax)*4),cr=-1,P=PW,Q=-1;
 for(int r=r0;r<=r1;r++){int py=r>>2;if(r==r1||py!=cr){if(cr>=0&&Q>=P){double z=s[0][2]+zx*(P-s[0][0])+zy*(cr-s[0][1]);float*q=zb[cr];for(int x=P;x<=Q;x++,z+=zx)if(z<q[x])q[x]=z;}P=PW;Q=-1;cr=py;if(r==r1)break;}
  double y=r*.25,a=1e9,b=-1e9;for(int i=0;i<3;i++){int j=(i+1)%3;double y0=s[i][1],y1=s[j][1];if(y0==y1)continue;int u=y0<y1?i:j,v=y0<y1?j:i;if(y>=s[u][1]&&y<s[v][1]){double x=s[u][0]+(s[v][0]-s[u][0])*(y-s[u][1])/(s[v][1]-s[u][1]);if(x<a)a=x;if(x>b)b=x;}}
  if(b<=a)continue;double o=(r&1)?.25:0;int k0=ceil((a-o)*2),k1=(int)ceil((b-o)*2)-1;if(k0<0)k0=0;if(k1>2*PW-1)k1=2*PW-1;if(k1>=k0){if((k0>>1)<P)P=k0>>1;if((k1>>1)>Q)Q=k1>>1;}}}
typedef struct{int nv;float(*v)[3];int*ix;}IM;static IM im[1025];
static void mkim(IM*q,const float*p,int n){q->v=malloc(n*36);q->ix=malloc(n*12);q->nv=0;for(int i=0;i<3*n;i++){int k;for(k=q->nv-1;k>=0;k--)if(q->v[k][0]==p[3*i]&&q->v[k][1]==p[3*i+1]&&q->v[k][2]==p[3*i+2])break;if(k<0){k=q->nv++;memcpy(q->v[k],p+3*i,12);}q->ix[i]=k;}}
static void drawm(const IM*q,int n,const unsigned char*c,const double*R,const double*T,const double*E,const double*F,float(*zb)[PW]){static __thread float vv[8192][3],sv[8192][3];float G[12];{double r0=R?R[0]:1,r1=R?R[1]:0,tx=(T?T[0]:0)-E[0],ty=(T?T[1]:0)-E[1],tz=(T?T[2]:0)-E[2];for(int j=0;j<3;j++){double a=F[3*j],b=F[3*j+1],d=F[3*j+2];G[4*j]=a*r0-d*r1;G[4*j+1]=b;G[4*j+2]=a*r1+d*r0;G[4*j+3]=a*tx+b*ty+d*tz;}}
 int m0=q->nv;for(int i=0;i<m0;i++){float x=q->v[i][0],y=q->v[i][1],z=q->v[i][2];float a=G[0]*x+G[1]*y+G[2]*z+G[3],b=G[4]*x+G[5]*y+G[6]*z+G[7],d=G[8]*x+G[9]*y+G[10]*z+G[11];vv[i][0]=a;vv[i][1]=b;vv[i][2]=d;float w=1/d;sv[i][0]=PW/2+(float)FO*a*w;sv[i][1]=PH/2-(float)FO*b*w;sv[i][2]=.1f-w;}
 for(int i=0;i<n;i++){const int*ix=q->ix+3*i;int in=(vv[ix[0]][2]>10)+(vv[ix[1]][2]>10)+(vv[ix[2]][2]>10);if(!in)continue;double s[4][3];int m=0;
  if(in==3){m=3;const float*a=sv[ix[0]],*b=sv[ix[1]],*d=sv[ix[2]];if((a[0]<0&&b[0]<0&&d[0]<0)||(a[1]<0&&b[1]<0&&d[1]<0)||(a[0]>PW&&b[0]>PW&&d[0]>PW)||(a[1]>PH&&b[1]>PH&&d[1]>PH))continue;if(!c||(c[i]&1)){if((b[0]-a[0])*(d[1]-a[1])-(d[0]-a[0])*(b[1]-a[1])>=0)continue;}for(int j=0;j<3;j++){s[0][j]=a[j];s[1][j]=b[j];s[2][j]=d[j];}tri((const double(*)[3])s,zb);continue;}
  double pl[4][3];for(int k=0;k<3;k++){int j=(k+1)%3;float*A_=vv[ix[k]],*B_=vv[ix[j]];if(A_[2]>10){for(int z=0;z<3;z++)pl[m][z]=A_[z];m++;}if((A_[2]>10)!=(B_[2]>10)){double f=(10-A_[2])/(B_[2]-A_[2]);for(int z=0;z<3;z++)pl[m][z]=A_[z]+f*(B_[z]-A_[z]);pl[m][2]=10.0001;m++;}}
  for(int k=0;k<m;k++){double d=pl[k][2];s[k][0]=PW/2+FO*pl[k][0]/d;s[k][1]=PH/2-FO*pl[k][1]/d;s[k][2]=.1-1/d;}
  if(!c||(c[i]&1)){double ar=(s[1][0]-s[0][0])*(s[2][1]-s[0][1])-(s[2][0]-s[0][0])*(s[1][1]-s[0][1]);if(ar>0)continue;}
  for(int k=1;k+1<m;k++){double a[3][3];memcpy(a[0],s[0],24);memcpy(a[1],s[k],24);memcpy(a[2],s[k+1],24);tri((const double(*)[3])a,zb);}}}
void mk(int s,const float*p,int n){mkim(&im[s<0?1024:s],p,n);}
static inline int box(int(*I)[PW+1],int x0,int y0,int x1,int y1){return I[y1][x1]-I[y0][x1]-I[y1][x0]+I[y0][x0];}
// D: n*4 x,y,z,yaw ; st model; jm mask of allowed mains. out: score, yaw,pit, main, clr[6], tot[6]
double pano(const double*E,int n,const double*D,const int*st,int jm,double*out){double cx=0,cy=0,cz=0;for(int i=0;i<n;i++)if(jm>>i&1||1){double d=hypot(D[4*i]-E[0],D[4*i+2]-E[2]),w=1/(d*d);cx+=w*D[4*i];cy+=w*(D[4*i+1]+70);cz+=w*D[4*i+2];out[0]+=0;}double w=0;for(int i=0;i<n;i++){double d=hypot(D[4*i]-E[0],D[4*i+2]-E[2]);w+=1/(d*d);}cx=cx/w-E[0];cy=cy/w-E[1];cz=cz/w-E[2];
 double yaw=atan2(cx,cz),pit=atan2(cy,hypot(cx,cz)),c=cos(yaw),s=sin(yaw),cp=cos(pit),sp=sin(pit),F[9]={-c,0,s,-sp*s,cp,-sp*c,cp*s,sp,cp*c};int tot[6];
 for(int y=0;y<PH;y++)for(int x=0;x<PW;x++){Z0[y][x]=9;ID[y][x]=-1;}
 for(int i=0;i<n;i++){for(int y=0;y<PH;y++)for(int x=0;x<PW;x++)ZM[y][x]=9;double R[2]={cos(D[4*i+3]),sin(D[4*i+3])};drawm(&im[st[i]],MS[st[i]],0,R,D+4*i,E,F,ZM);int t=0;for(int y=0;y<PH;y++){int q=0;for(int x=0;x<PW;x++){int v=ZM[y][x]<8;t+=v;q+=v;IU[i][y+1][x+1]=IU[i][y][x+1]+q;if(ZM[y][x]<Z0[y][x]){Z0[y][x]=ZM[y][x];ID[y][x]=i;}}}tot[i]=t;}
 for(int y=0;y<PH;y++)for(int x=0;x<PW;x++)ZM[y][x]=9;drawm(&im[1024],TN,TC,0,0,E,F,ZM);
 for(int i=0;i<n;i++)for(int y=0;y<PH;y++){int q=0;for(int x=0;x<PW;x++){q+=ID[y][x]==i&&Z0[y][x]<ZM[y][x];IC[i][y+1][x+1]=IC[i][y][x+1]+q;}}
 double B=-1;int bx=0,by=0,bm=0;for(int pass=0;pass<2;pass++){int X0=pass?bx-2:0,X1=pass?bx+2:PW-64,Y0=pass?by-2:0,Y1=pass?by+2:PH-48,S=pass?1:3;if(X0<0)X0=0;if(Y0<0)Y0=0;if(X1>PW-64)X1=PW-64;if(Y1>PH-48)Y1=PH-48;
  for(int y=Y0;y<=Y1;y+=S)for(int x=X0;x<=X1;x+=S){double v[6],vm[6];double sum=0;for(int i=0;i<n;i++){v[i]=0;vm[i]=0;if(tot[i]<4)continue;int k=box(IC[i],x,y,x+64,y+48);if(k<4)continue;vm[i]=(double)k/tot[i];v[i]=(.2+.8*(fmin(k,768)-4)/764)*vm[i]*1000;sum+=v[i];}
   for(int i=0;i<n;i++)if((jm>>i&1)&&vm[i]>=.62&&box(IU[i],x+30,y+22,x+34,y+26)){double q=sum+v[i]+2400;if(q>B){B=q;bx=x;by=y;bm=i;}}}if(B<0)break;}
 if(B<0)return 0;double px=(bx+32-PW/2)/FO,py=-(by+24-PH/2)/FO;double d[3]={F[0]*px+F[3]*py+F[6],F[1]*px+F[4]*py+F[7],F[2]*px+F[5]*py+F[8]};out[0]=B;out[1]=atan2(d[0],d[2]);out[2]=atan2(d[1],hypot(d[0],d[2]));out[3]=bm;for(int i=0;i<n;i++){out[4+i]=box(IC[i],bx,by,bx+64,by+48);out[10+i]=tot[i];}return B;}
