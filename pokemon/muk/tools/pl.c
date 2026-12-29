#include "gw.c"
typedef struct{double p[3];int ch[4];short adv[4];float v;char ex;}Pose;
typedef struct{float*V;int gw,gh,ny,seg,idl;double x0,z0,gs,R,turn;float wt;Pose*P;int np,cap;}Wk;
static Wk K[4];static int inited=0;
void ini(const char*f){if(!inited){init(f);inited=1;}}
static void ctx(Wk*k){V=k->V;gw=k->gw;gh=k->gh;ny=k->ny;seglen=k->seg;IDL=k->idl;x0=k->x0;z0=k->z0;gs=k->gs;RR=k->R;TT_=k->turn;}
void setw(int i,const char*f,double x_0,double z_0,int w,int h,double g,int nyaw,int seg,double R,double turn,int idl,double wt){loadv(f,x_0,z_0,w,h,g,nyaw,seg,R,turn,idl);Wk*k=K+i;if(k->V)free(k->V);k->V=V;k->gw=w;k->gh=h;k->ny=nyaw;k->seg=seg;k->idl=idl;k->x0=x_0;k->z0=z_0;k->gs=g;k->R=R;k->turn=turn;k->wt=wt;}
static int newp(Wk*k,double*p){if(k->np==k->cap){k->cap=k->cap?2*k->cap:4096;k->P=realloc(k->P,k->cap*sizeof(Pose));}Pose*q=k->P+k->np;memcpy(q->p,p,24);q->ex=0;q->v=0;return k->np++;}
static void expand(Wk*k,int id){ctx(k);double p[3];memcpy(p,k->P[id].p,24);int c[4];short a[4];float v=1e6;int goal=val(p)==0;for(int o=0;o<3;o++){double s[3]={p[0],p[1],p[2]};int n=walk(s,o,k->seg,k->R,k->turn);a[o+1]=n+(n<k->seg?k->idl:0);double vv=val(s)+a[o+1];if(vv<v)v=vv;c[o+1]=newp(k,s);}Pose*q=k->P+id;c[0]=id;a[0]=k->idl;memcpy(q->ch,c,16);memcpy(q->adv,a,8);q->v=goal?0:v;q->ex=1;}
typedef struct{uint32_t S;int t0;int t[4],id[4];float sc;short act;int n;}Nd;
static inline uint32_t adv(uint32_t s,int n){while(n--)s=s*0x343FD+0x269EC3;return s;}
static uint32_t JA[129],JC[129];static uint32_t jmp(uint32_t s,int n){while(n>128){s=s*JA[128]+JC[128];n-=128;}return s*JA[n]+JC[n];}
static int cmp(const void*a,const void*b){float x=((Nd*)a)->sc,y=((Nd*)b)->sc;return x<y?-1:x>y;}
// walkers nw with (t,pose); options: r in 0..1, n free R steps in 0..nmax-1. returns first action r+2*n
int plan(int nw,const int*tt,const double*ps,int T0,uint32_t seed,int W,int H,int nmax,int freeb,double lamr,double lamn,double*best){
 if(!JA[0]){JA[0]=1;JC[0]=0;for(int i=1;i<129;i++){JA[i]=JA[i-1]*0x343FD;JC[i]=JC[i-1]*0x343FD+0x269EC3;}}
 int no=2*nmax;Nd*A=malloc(sizeof(Nd)*W),*B=malloc(sizeof(Nd)*W*no);int na=1;A[0].S=seed;A[0].t0=T0;A[0].n=0;A[0].act=-1;A[0].sc=0;
 for(int i=0;i<nw;i++){K[i].np=0;A[0].t[i]=tt[i];double p[3]={ps[3*i],ps[3*i+1],ps[3*i+2]};A[0].id[i]=newp(K+i,p);}
 float pen0=0;
 for(int j=0;j<H;j++){int nb=0;for(int a=0;a<na;a++)for(int o=0;o<no;o++){int r=o&1,n=o>>1;Nd x=A[a];int t0=x.t0,te=t0+16+n+freeb;int done=0;if(j==0)x.act=o;
   for(;;){int bi=-1;for(int i=0;i<nw;i++)if(x.t[i]<=te&&(bi<0||x.t[i]<x.t[bi]))bi=i;if(bi<0)break;int t=x.t[bi];int d=t-1-t0;if(d<0)d=0;int m=4*((d<16?d:16)*r+(d>16?(d-16<n?d-16:n):0));if(m<done)m=done;x.S=jmp(x.S,m-done);done=m;Wk*k=K+bi;if(!k->P[x.id[bi]].ex)expand(k,x.id[bi]);
     x.S=x.S*0x343FD+0x269EC3;int c=0;if((((x.S>>16)*200)>>16)>=100){x.S=x.S*0x343FD+0x269EC3;c=1+(((x.S>>16)*300)>>16)%3;}Pose*q=k->P+x.id[bi];x.t[bi]=t+q->adv[c];x.id[bi]=q->ch[c];}
   int tot=4*(16*r+n);x.S=jmp(x.S,tot-done);x.t0=te;float pen=(j==0&&0)?0:0;x.n=x.n+r+(n<<8);x.sc=lamr*(x.n&255)+lamn*(x.n>>8);for(int i=0;i<nw;i++){Wk*k=K+i;if(!k->P[x.id[i]].ex)expand(k,x.id[i]);x.sc+=k->wt*(x.t[i]+k->P[x.id[i]].v);}(void)pen;B[nb++]=x;}
  qsort(B,nb,sizeof(Nd),cmp);na=0;static uint32_t hs[1<<18];static int hv[1<<18];static int hc=0;hc++;for(int i=0;i<nb&&na<W;i++){uint32_t h=(B[i].S*2654435761u^(uint32_t)B[i].t0*97u);uint32_t z=h>>14;int dup=0;for(;hv[z]==hc;z=(z+1)&((1<<18)-1))if(hs[z]==h){dup=1;break;}if(dup)continue;hv[z]=hc;hs[z]=h;A[na++]=B[i];}}
 int a=A[0].act;*best=A[0].sc;(void)pen0;free(A);free(B);return a;}
