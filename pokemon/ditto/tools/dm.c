#include "/srv/sim/s/cart.c"
/* three Dittos and apples at rest. One step per call. units: block 1 */
#define RAD 59.8f
typedef struct{ float x,y,z,yaw,at,ex; int an,st,tg,turn,rt; } D;   /* st 0 idle 1 turn 2 run 3 turn2 4 eat */
static const float ASP[8]={.5f,.5f,.6f,.5f,.7f,.6f,.6f,.6f}, ALN[8]={96,30,30,40,75,30,60,85};
static int badg(int t){ switch(t){case 0x007F66:case 0x00FF00:case 0x337FB2:case 0x4CCCCC:case 0x7F6633:case 0x7F667F:case 0xFF0000:case 0xFF4C19:case 0xFF7FB2:return 1;} return 0; }
static int walk(const Course*C,D*v,float dx,float dz){ Gr g,h; ground(C,1,v->x+dx,v->z+dz,&g); if(badg(g.t))return 1; float l=sqrtf(dx*dx+dz*dz); if(l>0){ ground(C,1,v->x+dx/l*RAD,v->z+dz/l*RAD,&h); if(badg(h.t))return 1; } v->x+=dx; v->z+=dz; v->y=g.h; return 0; }
static float wr2(float a){ a-=(int)(a/TAU)*TAU; if(a<0)a+=TAU; return a; }
static int turn(D*v,float t,float sp){ float y=wr2(v->yaw),d=t-y; if(fabsf(d)>sp){ float s=d>0?1:-1; if(fabsf(d)>=PI)s=-s; v->yaw=y+s*sp; return 0; } v->yaw=t; return 1; }
static float hd(float dx,float dz){ float h=atan2f(dx,dz); return h<0?h+TAU:h; }
static void an(D*v,int a){ if(v->an!=a){v->an=a;v->at=0;} v->rt=0; }
typedef struct{ float t,x,z,life; } Ap;
/* log: n x 3 x (x,z,yaw,at,an,st,target) */
int dsize(void){return sizeof(D);}
int run(const Course*C,int n,const Ap*A,D*v,int t0,int t1,float*log,int*hit){ const float H=(float)(80.0f*0.033); R=C->ram; *hit=0;
  for(int t=t0;t<t1;t++){
    for(int k=0;k<n;k++)if((int)A[k].t==t)for(int i=0;i<3;i++){ D*d=&v[i]; float dx=A[k].x-d->x,dz=A[k].z-d->z,q=sqrtf(dx*dx+dz*dz); if(q<75.f&&d->st!=4)++*hit; if(q<45.f)++*hit; if(d->st!=4&&q<600.f){ d->tg=k; d->st=1; an(d,1); d->ex=hd(dx,dz); } }
    for(int i=0;i<3;i++){ D*d=&v[i]; const Ap*a=d->tg>=0?&A[d->tg]:0; int alive=a&&t<a->t+a->life; 
      if(d->st==4&&d->rt){ d->rt=0; if(!alive){ d->st=0; d->tg=-1; an(d,0); } }
      if((d->st==2)&&!alive){ d->st=0; d->tg=-1; an(d,0); }
      if(d->st==1){ if(turn(d,d->ex,.1f)){ d->st=2; an(d,2);} }
      if(d->st==2){ float dx=a->x-d->x,dz=a->z-d->z,l=sqrtf(dx*dx+dz*dz); if(l<1e-3f)l=1; if(walk(C,d,dx/l*H,dz/l*H)){ d->st=0; an(d,0);} else { turn(d,hd(dx,dz),.1f); dx=a->x-d->x;dz=a->z-d->z; l=sqrtf(dx*dx+dz*dz); if(fabsf(l-50.f)<H||l<50.f){ d->st=3; d->ex=hd(dx,dz);} } }
      else if(d->st==3){ if(turn(d,d->ex,.1f)){ d->st=4; an(d,7);} }
      else if(d->st==4&&a){ turn(d,hd(a->x-d->x,a->z-d->z),.1f); }
      d->at+=ASP[d->an]; if(d->at>=ALN[d->an]){ d->at-=ALN[d->an]; d->rt=1; } }
    float cx[3],cz[3]; for(int i=0;i<3;i++){cx[i]=v[i].x;cz[i]=v[i].z;}
    for(int i=0;i<3;i++)for(int j=i+1;j<3;j++){ float dx=cx[i]-cx[j],dz=cz[i]-cz[j],l=sqrtf(dx*dx+dz*dz),o=2*RAD-l; if(o>0){ if(l<1e-3f)l=1; o/=2; walk(C,&v[i],dx/l*o,dz/l*o); cx[i]=v[i].x;cz[i]=v[i].z; walk(C,&v[j],-dx/l*o,-dz/l*o); cx[j]=v[j].x;cz[j]=v[j].z; } }
    float*L=log+(t-t0)*21; for(int i=0;i<3;i++){ D*d=&v[i]; L[7*i]=d->x;L[7*i+1]=d->z;L[7*i+2]=d->yaw;L[7*i+3]=d->at;L[7*i+4]=d->an;L[7*i+5]=d->st;L[7*i+6]=d->tg; } }
  return 0; }
