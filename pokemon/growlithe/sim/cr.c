#include "/srv/sim/s/cart.c"
/* three Growlithes on the plateau. events: kind 0 apple at rest, 1 Pester Ball burst */
enum{IDLE,RUN,TURN,EAT,SHAKE,REST};
typedef struct{ float x,y,z,yaw,t; int an,st,tg,restc; float bx,bz; } V;
typedef struct{ int step,kind; float x,z; } Ev;
static const float SP[8]={.6f,.5f,.5f,1.f,.4f,.5f,.7f,.7f}, LN[8]={140,36,24,40,90,120,90,55};
static int bad(int t){ switch(t){case 0x007F66:case 0x00FF00:case 0x337FB2:case 0x4CCCCC:case 0x7F6633:case 0x7F667F:case 0xFF0000:case 0xFF4C19:case 0xFF7FB2:return 1;} return 0; }
static unsigned char GR[1100][700]; static float GH[1100][700];
void grid(const Course*C){ R=C->ram; for(int i=0;i<1100;i++)for(int j=0;j<700;j++){ Gr g; ground(C,5,-2200+5*j,-3000+5*i,&g); GR[i][j]=bad(g.t); GH[i][j]=g.h; } }
static int gb(float x,float z,float*h){ int j=(int)((x+2200)/5+.5f),i=(int)((z+3000)/5+.5f); if(i<0||j<0||i>=1100||j>=700)return 1; if(h)*h=GH[i][j]; return GR[i][j]; }
int isbad(float x,float z){ return gb(x,z,0); }
static int mv(const Course*C,V*v,float dx,float dz){ float h; if(gb(v->x+dx,v->z+dz,&h))return 1; float l=sqrtf(dx*dx+dz*dz); if(l>0&&gb(v->x+dx/l*81.4f,v->z+dz/l*81.4f,0))return 1; v->x+=dx; v->z+=dz; v->y=h; return 0; }
static float w2(float a){ while(a<0)a+=6.2831853f; while(a>=6.2831853f)a-=6.2831853f; return a; }
static int trn(V*v,float t,float s){ float d=w2(t)-w2(v->yaw); if(d>3.14159265f)d-=6.2831853f; if(d<-3.14159265f)d+=6.2831853f; if(fabsf(d)>s){ v->yaw=w2(v->yaw+(d>0?s:-s)); return 0; } v->yaw=w2(t); return 1; }
static void an(V*v,int a){ if(v->an!=a){v->an=a;v->t=0;} }
#define LIFE 337
int crowd(const Course*C,V*v,const Ev*e,int ne,int steps){ R=C->ram;
  for(int s=0;s<steps;s++){
    for(int k=0;k<ne;k++)if(e[k].step==s)for(int i=0;i<3;i++){ V*q=&v[i]; float d=hypotf(q->x-e[k].x,q->z-e[k].z); if(q->st==SHAKE||q->st==REST&&0)continue;
        if(e[k].kind==0){ if(d<600&&q->st!=REST){ q->tg=k; q->st=RUN; an(q,3); } } else if(d<150&&q->st!=REST){ q->st=SHAKE; an(q,6); q->bx=e[k].x; q->bz=e[k].z; } }
    for(int i=0;i<3;i++){ V*q=&v[i]; int al=q->tg>=0&&s<e[q->tg].step+LIFE;
      if((q->st==IDLE||q->st==REST)){ int b=-1; float bd=600; for(int k=0;k<ne;k++)if(!e[k].kind&&e[k].step<=s&&s<e[k].step+LIFE){ float d=hypotf(q->x-e[k].x,q->z-e[k].z); if(d<bd){bd=d;b=k;} } if(b>=0&&b!=q->tg){ q->tg=b; q->st=RUN; an(q,3); al=1; } else q->st=IDLE; }
      if(q->st==RUN){ if(!al){q->st=IDLE;an(q,0);} else { float dx=e[q->tg].x-q->x,dz=e[q->tg].z-q->z,l=sqrtf(dx*dx+dz*dz)+1e-6f; if(mv(C,q,dx/l*5.28f,dz/l*5.28f)){q->st=IDLE;an(q,0);} else { trn(q,atan2f(dx,dz),.1f); float d=hypotf(e[q->tg].x-q->x,e[q->tg].z-q->z); if(fabsf(d-100)<5.28f||d<100)q->st=TURN; } } }
      else if(q->st==TURN){ if(!al){q->st=IDLE;an(q,0);} else if(trn(q,atan2f(e[q->tg].x-q->x,e[q->tg].z-q->z),.1f)){ q->st=EAT; an(q,5); } }
      else if(q->st==EAT){ if(al)trn(q,atan2f(e[q->tg].x-q->x,e[q->tg].z-q->z),.1f); }
      else if(q->st==SHAKE)trn(q,atan2f(q->bx-q->x,q->bz-q->z),.1f);
      q->t+=SP[q->an]; if(q->t>=LN[q->an]){ q->t-=LN[q->an]; if(q->st==SHAKE){q->st=IDLE;an(q,0);} else if(q->st==EAT&&!al){q->st=REST;} } }
    for(int i=0;i<3;i++)for(int j=i+1;j<3;j++){ V*a=&v[i],*b=&v[j]; float dx=b->x-a->x,dy=b->y-a->y,dz=b->z-a->z,d=sqrtf(dx*dx+dy*dy+dz*dz),f=162.8f-d; if(f>0){ float l=sqrtf(dx*dx+dz*dz)+1e-6f; dx*=f/2/l; dz*=f/2/l; mv(C,a,-dx,-dz); mv(C,b,dx,dz); } }
  } return 0; }
