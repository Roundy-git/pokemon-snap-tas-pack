#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#include <string.h>
typedef struct{float a,b,c;uint32_t lc,rc,lp,rp;}N; typedef struct{float a,b,c,d;uint32_t s;}P;
static N t[6000];static P p[5000];
static uint32_t sw(uint32_t x){return __builtin_bswap32(x);}
static uint32_t sd;static uint32_t rn(){sd=sd*214013u+2531011u;return sd>>16;}
static int g(float x,float z,float*h){x/=100.f;z/=100.f;uint32_t n=0;uint32_t q;for(;;){N*k=t+n;if(k->a*x+k->b*z+k->c<=0){if(k->rp!=~0u){q=k->rp;break;}n=k->rc;}else{if(k->lp!=~0u){q=k->lp;break;}n=k->lc;}if(n==~0u){*h=0;return 0;}}
 P*r=p+q;*h=r->c==0?0:-(r->a*x+r->b*z+r->d)/r->c*100.f;return r->s>>8;}
static int bad(int s){return s==0x7f66||s==0xff00||s==0x337fb2||s==0x4ccccc||s==0x7f6633||s==0x7f667f||s==0xff0000||s==0xff4c19||s==0xff7fb2;}
#define TAU 6.2831853f
static float wr(float a){float r=a-(int)(a/TAU)*TAU;return r<0?r+TAU:r;}
int main(int c,char**v){FILE*f=fopen("tree.bin","rb");fread(t,28,6000,f);fclose(f);f=fopen("pat.bin","rb");int np=fread(p,20,5000,f);fclose(f);
 for(uint32_t*w=(void*)t;w<(uint32_t*)(t+6000);w++)*w=sw(*w);for(uint32_t*w=(void*)p;w<(uint32_t*)(p+np);w++)*w=sw(*w);
 float sp[4][3]={{2457.3,-585.4,-1.472},{1801.4,1588,-1.754},{-648.7,3039.9,.718},{1322.1,3523.8,-.87}};
 for(int G=0;G<4;G++){float e[6]={1e9,-1e9,1e9,-1e9,1e9,-1e9};long st=0;for(int run=0;run<20000;run++){sd=run*2654435761u+G;float x=sp[G][0],z=sp[G][1],yaw=sp[G][2],y;g(x,z,&y);
  for(int w=0;w<40;w++){int k=rn()%300%3;float ny=wr(yaw+(k==0?TAU/12:k==1?-TAU/12:TAU/2));float cx=x+sinf(ny)*500,cz=z+cosf(ny)*500,bd=wr(ny+TAU/2),ts=20*.033f/500,px=x,pz=z;int len=60+rn()%600;
   for(int i=0;i<len;i++){bd=wr(bd+ts);float yy=wr(bd+TAU/4);float nx=sinf(bd)*500+cx,nz=cosf(bd)*500+cz,dx=nx-px,dz=nz-pz;px=nx;pz=nz;float h,h2;st++;
    if(bad(g(x+dx,z+dz,&h)))break;float l=sqrtf(dx*dx+dz*dz);if(bad(g(x+dx/l*130,z+dz/l*130,&h2)))break;x+=dx;z+=dz;y=h;float D=yy-wr(yaw);if(fabsf(D)>.1f){float s=D>0?1:-1;if(fabsf(D)>=TAU/2)s=-s;yaw=wr(yaw+s*.1f);}else yaw=yy;
    float q[3]={x,y,z};for(int j=0;j<3;j++){if(q[j]<e[2*j])e[2*j]=q[j];if(q[j]>e[2*j+1])e[2*j+1]=q[j];}}}}
  printf("G%d steps %ld x %.0f..%.0f y %.1f..%.1f z %.0f..%.0f\n",G+1,st,e[0],e[1],e[2],e[3],e[4],e[5]);}}
