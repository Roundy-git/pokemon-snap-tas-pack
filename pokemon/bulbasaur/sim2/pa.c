#include "/srv/sim/s/cart.c"
#include <time.h>
typedef struct{ float x,y,z,yaw; int a,t; } Mn; float pe_eval(const float*,float,float,int,const Mn*,int*); int pe_has(int,int);
static int badg(int t){ switch(t){case 0x007F66:case 0x00FF00:case 0x337FB2:case 0x4CCCCC:case 0x7F6633:case 0x7F667F:case 0xFF0000:case 0xFF4C19:case 0xFF7FB2:return 1;} return 0; }
static const Course*CC; static int BK=1; static int grd(float x,float z,float*h){ Gr g; ground(CC,BK,x,z,&g); *h=g.h; return badg(g.t); }
#include "/srv/bb/ey.h"
static unsigned long long rs; static double U(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return (rs>>11)*(1.0/9007199254740992.0); } static double N01(void){ return sqrt(-2*log(U()+1e-300))*cos(6.283185307*U()); }
typedef struct{ int e; float b,yaw,pit,ax,az; Mn m[4]; } St_;
typedef struct{ int n,mode,j2,ne; float H,sep; const float*E; } Cf;   /* mode 1: all face one apple. E: x,y,z,m,cp rows */
static float CT[10][322][3]; void setct(const float*p){memcpy(CT,p,sizeof CT);}
static void cen(const Mn*m,float*c){ const float*p=CT[m->a][m->t]; float s=sinf(m->yaw),k=cosf(m->yaw); c[0]=m->x+p[0]*k+p[2]*s; c[1]=m->y+p[1]; c[2]=m->z-p[0]*s+p[2]*k; }
static int geo(const Cf*f,St_*s){ float c[4][3]; const float*e=f->E+5*s->e; for(int k=0;k<f->n;k++){ Mn*m=s->m+k; if(!pe_has(m->a,m->t))return 0; if(grd(m->x,m->z,&m->y))return 0; if(f->mode==1){ float dx=s->ax-m->x,dz=s->az-m->z,d=hypotf(dx,dz); m->yaw=atan2f(dx,dz); if(m->a==9&&(d<66||d>150)||m->a==4&&d<70)return 0; } if(hypotf(m->x-e[0],m->z-e[2])<200)return 0; cen(m,c[k]);
   for(int j=0;j<k;j++){ float dx=c[k][0]-c[j][0],dy=c[k][1]-c[j][1],dz=c[k][2]-c[j][2]; if(dx*dx+dy*dy+dz*dz<(f->sep-.5f)*(f->sep-.5f))return 0; if(hypotf(dx,dz)<(m->a==9&&s->m[j].a==9?f->H:60))return 0; } }
   for(int k=0;k<f->j2;k++)if(s->m[k].a!=9||s->m[k].t<92||s->m[k].t>114)return 0; return 1; }
static float ev(const Cf*f,const St_*s,int*o){ const float*e=f->E+5*s->e; float eye[3]={e[0],100+s->b,e[2]}; return pe_eval(eye,s->yaw,s->pit,f->n,s->m,o); }
static const int SP[10]={6,20,6,4,2,2,2,4,4,1},LA[10]={120,320,48,80,80,80,70,20,140,176}; int XA=0;
static void rp(const Cf*f,int k,Mn*m){ if(XA&&k>0&&k>=f->j2&&U()<.6){ static const int L_[7]={5,6,8,3,1,2,7}; m->a=L_[(int)(7*U())]; m->t=SP[m->a]*(int)(LA[m->a]/SP[m->a]*U()); return; } if(k<f->j2){m->a=9;m->t=92+(int)(23*U());return;} if(k==0||U()<.75){ m->a=9; m->t=U()<.5?92+(int)(23*U()):(int)(176*U()); } else { m->a=4; m->t=2*(int)(40*U()); } }
static void fresh(const Cf*f,St_*s){ for(;;){ s->e=f->ne*U(); s->b=28*U()-14; const float*e=f->E+5*s->e; s->yaw=6.283f*U(); float d=250+230*U(); for(int k=0;k<f->n;k++){ Mn*m=s->m+k; rp(f,k,m); m->yaw=6.283f*U(); if(!k){m->x=e[0]+d*sinf(s->yaw);m->z=e[2]+d*cosf(s->yaw);} else { float a=s->yaw+3.6f*U()-1.8f,r=181+40*U(); m->x=s->m[0].x+r*sinf(a);m->z=s->m[0].z+r*cosf(a); } } s->ax=s->m[0].x+220*U()-110; s->az=s->m[0].z+220*U()-110; if(!geo(f,s))continue; s->pit=atan2f(s->m[0].y+60+(s->m[0].t>94&&s->m[0].t<112?60:0)-100-s->b,d); return; } }
float panneal(const Course*C,const Cf*f,St_*best,double secs,unsigned long long seed,int N,int*nr,const St_*init){ CC=C; R=C->ram; rs=seed*2654435761ULL+88172645463325252ULL; for(int i=0;i<20;i++)U(); clock_t t0=clock(); float B=-1; int runs=0;
  while((clock()-t0)<secs*CLOCKS_PER_SEC){ St_ s,q; float v=-1; if(init){s=*init;v=ev(f,&s,0);} else for(int i=0;i<60;i++){ fresh(f,&q); float w=ev(f,&q,0); if(w>v){v=w;s=q;} } runs++; if(v>B){B=v;*best=s;}
    for(int it=0;it<N;it++){ if((it&255)==0&&(clock()-t0)>secs*CLOCKS_PER_SEC)break; float F_=1-(float)it/N,g=(.05f+F_)*pow(10,-1.2*U())*(init?.5f:1.6f); q=s; int mv=1+(U()<.35)+(U()<.15); while(mv--){ double c=U();
        if(c<.2){q.yaw+=.06*g*N01();q.pit+=.06*g*N01();}
        else if(c<.42){int k=f->n*U();q.m[k].x+=30*g*N01();q.m[k].z+=30*g*N01();}
        else if(c<.5){float dx=30*g*N01(),dz=30*g*N01();for(int k=0;k<f->n;k++){q.m[k].x+=dx;q.m[k].z+=dz;}q.ax+=dx;q.az+=dz;}
        else if(c<.58){q.ax+=30*g*N01();q.az+=30*g*N01();int k=f->n*U();if(f->mode!=1)q.m[k].yaw+=.9*g*N01();}
        else if(c<.66){float a=.25*g*N01(),cx=q.m[0].x,cz=q.m[0].z,cc=cosf(a),ss=sinf(a);if(U()<.5){const float*e=f->E+5*q.e;cx=e[0];cz=e[2];q.yaw+=a;}
#define RO(X,Z) {float x=X-cx,z=Z-cz;X=cx+x*cc+z*ss;Z=cz-x*ss+z*cc;}
          for(int k=0;k<f->n;k++){RO(q.m[k].x,q.m[k].z)q.m[k].yaw+=a;}RO(q.ax,q.az)}
        else if(c<.82){int k=f->n*U();Mn*m=q.m+k;if(U()<.2)rp(f,k,m);else{int L=LA[m->a],d=(int)lround((1+6*g)*N01())*SP[m->a];m->t=((m->t+d)%L+L)%L;}}
        else {q.e+=(int)lround(8*g*N01());if(U()<.05)q.e=f->ne*U();if(q.e<0)q.e=0;if(q.e>=f->ne)q.e=f->ne-1;q.b+=8*g*N01();if(q.b>14.5)q.b=14.5;if(q.b<-14.5)q.b=-14.5;} }
      if(!geo(f,&q))continue; float w=ev(f,&q,0); if(w>=v||U()<exp((w-v)/(init?20*F_+1:70*F_*F_+2))){v=w;s=q;if(v>B){B=v;*best=s;}} } }
  *nr=runs; return B; }
int pscore(const Course*C,const Cf*f,const St_*s,int*o){ CC=C;R=C->ram; St_ q=*s; geo(f,&q); return ev(f,&q,o); }
