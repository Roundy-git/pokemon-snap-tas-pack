#include <math.h>
#include <string.h>
/* silhouette of a mesh as 64 rows of 64 bits; cell 3.2 units, centre at 30 above the feet */
void ras(const float*v,const int*t,int nt,float yaw,float d,unsigned long long*o){ memset(o,0,64*8); float c=cosf(yaw),s=sinf(yaw),D=sqrtf(d*d+70*70),cp=d/D,sp=70/D; for(int i=0;i<nt;i++){ float X[3],Y[3]; for(int k=0;k<3;k++){ const float*p=v+3*t[3*i+k]; float x=p[0]*c+p[2]*s,z=-p[0]*s+p[2]*c,y=p[1]-30; float dep=D+z*cp-y*sp,up=y*cp+z*sp; X[k]=x*D/dep/4.0f+32; Y[k]=up*D/dep/4.0f+32; }
  /* camera looks along +z, right hand = -x in game: u = x mirrored later */
  float x0=fminf(X[0],fminf(X[1],X[2])),x1=fmaxf(X[0],fmaxf(X[1],X[2])),y0=fminf(Y[0],fminf(Y[1],Y[2])),y1=fmaxf(Y[0],fmaxf(Y[1],Y[2])); int a=(int)floorf(x0),b=(int)ceilf(x1),e=(int)floorf(y0),f=(int)ceilf(y1); if(a<0)a=0;if(b>64)b=64;if(e<0)e=0;if(f>64)f=64; float A=(X[1]-X[0])*(Y[2]-Y[0])-(X[2]-X[0])*(Y[1]-Y[0]); if(fabsf(A)<1e-6f)continue;
  for(int y=e;y<f;y++)for(int x=a;x<b;x++){ float px=x+.5f,py=y+.5f; float w0=((X[1]-px)*(Y[2]-py)-(X[2]-px)*(Y[1]-py))/A,w1=((X[2]-px)*(Y[0]-py)-(X[0]-px)*(Y[2]-py))/A,w2=1-w0-w1; if(w0>=-.02f&&w1>=-.02f&&w2>=-.02f)o[y]|=1ULL<<x; } } }
