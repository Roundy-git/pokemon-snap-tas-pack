#include <math.h>
// first terrain hit step of ball path; tris world coords float[n][9]
static const float*T;static int N;void setT(const float*t,int n){T=t;N=n;}
int hit(const double*p0,const double*v0,const double*tg,double R,double*miss,double*at){double p[3]={p0[0],p0[1],p0[2]},v[3]={v0[0],v0[1],v0[2]};*miss=1e9;
 for(int s=0;s<420;s++){double a[3]={p[0],p[1],p[2]},d[3],q[3],dd=0,dq=0;v[1]-=.6;for(int k=0;k<3;k++){d[k]=v[k]*.5;p[k]+=d[k];q[k]=tg[k]-a[k];dd+=d[k]*d[k];dq+=d[k]*q[k];}double f=fmax(0,fmin(1,dq/dd)),m=0;for(int k=0;k<3;k++){double e=a[k]+f*d[k]-tg[k];m+=e*e;}m=sqrt(m);if(m<*miss){*miss=m;*at=s+f;}if(m<R)return -s-1;
  for(int i=0;i<N;i++){const float*t=T+9*i;double e1[3],e2[3],tv[3],P[3],Q[3];int out=0;for(int k=0;k<3;k++){double lo=fmin(t[k],fmin(t[3+k],t[6+k])),hi=fmax(t[k],fmax(t[3+k],t[6+k]));if(fmax(a[k],p[k])<lo-1||fmin(a[k],p[k])>hi+1){out=1;break;}}if(out)continue;for(int k=0;k<3;k++){e1[k]=t[3+k]-t[k];e2[k]=t[6+k]-t[k];tv[k]=a[k]-t[k];}
   P[0]=d[1]*e2[2]-d[2]*e2[1];P[1]=d[2]*e2[0]-d[0]*e2[2];P[2]=d[0]*e2[1]-d[1]*e2[0];double det=e1[0]*P[0]+e1[1]*P[1]+e1[2]*P[2];if(fabs(det)<1e-6)continue;double u=(tv[0]*P[0]+tv[1]*P[1]+tv[2]*P[2])/det;if(u<0||u>1)continue;Q[0]=tv[1]*e1[2]-tv[2]*e1[1];Q[1]=tv[2]*e1[0]-tv[0]*e1[2];Q[2]=tv[0]*e1[1]-tv[1]*e1[0];double w=(d[0]*Q[0]+d[1]*Q[1]+d[2]*Q[2])/det;if(w<0||u+w>1)continue;double h=(e2[0]*Q[0]+e2[1]*Q[1]+e2[2]*Q[2])/det;if(h>=0&&h<=1){at[0]=s;at[1]=a[0]+h*d[0];at[2]=a[1]+h*d[1];at[3]=a[2]+h*d[2];return s+1;}}}
 return 999;}
