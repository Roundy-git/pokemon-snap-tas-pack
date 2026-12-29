#include <math.h>
#include <stdint.h>
#include <string.h>
#include <stdlib.h>
static unsigned char*R; 
static uint32_t W(uint32_t a){unsigned char*p=R+(a&0x3fffff);return p[0]<<24|p[1]<<16|p[2]<<8|p[3];}
static float F(uint32_t a){uint32_t w=W(a);float f;memcpy(&f,&w,4);return f;}
void setram(unsigned char*r){R=r;}
static float spd(float x,float*c){float v=c[0]*(x*x*x*x)+c[1]*(x*x*x)+c[2]*(x*x)+c[3]*x+c[4]; if(v<0.0f&&v>-0.001f)v=0;return sqrtf(v);}
static float integ(float s,float e,float*c){float st=(e-s)/8,sum=0,x;int i;for(x=s+st,i=2;i<9;i++,x+=st){if(i%2==0)sum+=4.0f*spd(x,c);else sum+=2.0f*spd(x,c);}return (spd(s,c)+sum+spd(e,c))*st/3;}
/* InterpData: s16? type,numPoints(+2), f32 unk04, points +8, duration +c, paramPoints +10, speedFunc +14 */
int ERR; int SEG; 
float uni(uint32_t d,float p,int fix){int type=W(d)>>24,n=(W(d)&0xffff);uint32_t pp=W(d+0x10),sf=W(d+0x14);float dur=F(d+0xc);int s=0;float low=0,high=1,mid,ct,ct2,tt; float c[5];int lv=0;
 if(p==1.0f)return 1.0f; while(F(pp+4*(s+1))<p)s++; SEG=s; ERR=0;
 if(type==0){mid=(p-F(pp+4*s))/(F(pp+4*s+4)-F(pp+4*s));return (s+mid)/(n-1.0f);}
 for(int i=0;i<5;i++)c[i]=F(sf+20*s+4*i);
 tt=(p-F(pp+4*s))*dur;
 while(1){int up=0;lv++;mid=(low+high)*0.5f;ct2=ct=integ(low,mid,c);if(tt<ct+0.00001f)high=mid;else{low=mid;ct2=ct;tt=tt-ct;up=1;}
  if(fabsf(low-high)<0.00001f)break; if(!(tt>ct2+0.00001f||tt<ct2-0.00001f)){ if(up){ERR=lv; if(fix&&high-low>1e-4) continue;} break;}}
 return (s+mid)/(n-1.0f);}
void evalp(uint32_t d,float p,int fix,float*o){float t=uni(d,p,fix);int type=W(d)>>24,n=(W(d)&0xffff);uint32_t pt=W(d+8);int s;float w0,w1,w2,w3;
 if(t<1.0f){t*=(float)(n-1);s=(short)t;t-=s;}else{s=n-2;t=1.0f;}
 int b=s; if(type==3){float a=F(d+4),t2=t*t,t3=t2*t;w0=(2*t2-t3-t)*a;w1=(2-a)*t3+(a-3)*t2+1;w2=(a-2)*t3+(3-2*a)*t2+a*t;w3=(t3-t2)*a;}
 else if(type==2){float q=1-t,t2=t*t,t3=t2*t;w0=q*q*q/6;w1=(3*t3-6*t2+4)/6;w2=(3*(t2-t3+t)+1)/6;w3=t3/6;}
 else if(type==1){b=s*3;float q=1-t;w0=q*q*q;w1=3*t*q*q;w2=3*t*t*q;w3=t*t*t;}
 else {w0=1-t;w1=t;w2=w3=0;}
 for(int i=0;i<3;i++)o[i]=F(pt+12*b+4*i)*w0+F(pt+12*b+12+4*i)*w1+F(pt+12*b+24+4*i)*w2+F(pt+12*b+36+4*i)*w3;}
