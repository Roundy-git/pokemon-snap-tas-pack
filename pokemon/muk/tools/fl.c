#include <math.h>
// ok[h][w], seen in/out; step from cell centre positions in units of cells; R in cells
int fl(const unsigned char*ok,int h,int w,double R,double st,unsigned char*seen,int*qu,int nq){int hd=0;
#define OK(y,x) ((y)>=0&&(x)>=0&&(y)<h&&(x)<w&&ok[(y)*w+(x)])
 while(hd<nq){int p=qu[hd++],y=p/w,x=p%w;for(int k=0;k<64;k++){double dx=sin(k*M_PI/32),dy=cos(k*M_PI/32);for(double s=1;s<=st;s+=1){int X=lround(x+s*dx),Y=lround(y+s*dy);if(!OK(Y,X))break;if(!OK((int)lround(y+(s+R)*dy),(int)lround(x+(s+R)*dx)))break;if(!seen[Y*w+X]){seen[Y*w+X]=1;qu[nq++]=Y*w+X;}}}}return nq;}
