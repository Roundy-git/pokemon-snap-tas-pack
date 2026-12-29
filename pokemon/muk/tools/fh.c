#include "gw.c"
#define DT 20
typedef struct{int w,h,ny,seg,idl,nt;double x0,z0,gs,R,turn;float*F;float*U;}Fh;   // F: final reward grid (w*h*ny); U[tau][cell]
typedef struct{double p[3];int ch[3];short n[3];char ex;}Pose; typedef struct{Pose*P;int np,cap;}Tr;
static Fh K[4][2];static Tr TT[4];static int ini_=0;
void ini(const char*f){if(!ini_){init(f);ini_=1;}}
static inline int cell(Fh*k,double x,double z,double y){int a=lround((x-k->x0)/k->gs),b=lround((z-k->z0)/k->gs),c=((int)lround(wr(y)/TAU*k->ny))%k->ny;if(a<0||b<0||a>=k->w||b>=k->h)return -1;return (b*k->w+a)*k->ny+c;}
static float fin(Fh*k,double*s){int i=cell(k,s[0],s[1],s[2]);return i<0?-300:k->F[i];}
// skill: probability weight of getting the best choice
void build(int wi,int kind,double x0_,double z0_,int w,int h,double g,int nyw,int seg,double R,double turn,int idl,int nt,const float*F,double skill,double movepen){Fh*k=&K[wi][kind];if(k->U){free(k->U);free(k->F);}k->w=w;k->h=h;k->ny=nyw;k->seg=seg;k->idl=idl;k->nt=nt;k->x0=x0_;k->z0=z0_;k->gs=g;k->R=R;k->turn=turn;int N=w*h*nyw;k->F=malloc(4ul*N);memcpy(k->F,F,4ul*N);k->U=malloc(4ul*N*nt);
 mkbm(x0_-300,z0_-300,(int)((w*g+600)/4),(int)((h*g+600)/4));int ck=seg/DT+1;float*M=malloc(4ul*N*3*ck);int*E=malloc(12ul*N);short*A=malloc(6ul*N);char*O=calloc(N,1);
#pragma omp parallel for schedule(dynamic,4)
 for(int b=0;b<h;b++)for(int a=0;a<w;a++){double x=x0_+a*g,z=z0_+b*g;int o=ok(x,z);for(int c=0;c<nyw;c++){int i=(b*w+a)*nyw+c;O[i]=o;if(!o)continue;for(int q=0;q<3;q++){double y=c*TAU/nyw;int m=ck;double s[3];int n=seg;for(int j=1;j<=ck;j++){s[0]=x;s[1]=z;s[2]=y;int want=j*DT<seg?j*DT:seg;int r=fw(s,q,want,R,turn);M[(i*3l+q)*ck+j-1]=fin(k,s)-(j*DT<seg?movepen:0);if(r<want){n=r;for(;j<=ck;j++)M[(i*3l+q)*ck+j-1]=fin(k,s);break;}}(void)m;A[3*i+q]=n+(n<seg?idl:0);E[3*i+q]=cell(k,s[0],s[1],s[2]);}}}
 for(int t=0;t<nt;t++){float*U=k->U+(size_t)N*t;
#pragma omp parallel for
  for(int i=0;i<N;i++){if(!O[i]){U[i]=-300;continue;}if(t==0){U[i]=k->F[i];continue;}int ti=idl/DT;float v=t>=ti?k->U[(size_t)N*(t-ti)+i]:k->F[i],best=v,sum=3*v;for(int q=0;q<3;q++){int n=(A[3*i+q]+DT/2)/DT;if(n<1)n=1;int e=E[3*i+q];float u=t>=n?(e<0?-300:k->U[(size_t)N*(t-n)+e]):M[(i*3l+q)*ck+(t-1<ck?t-1:ck-1)];if(u>best)best=u;sum+=u;}U[i]=skill*best+(1-skill)*sum/6;}}
 free(M);free(E);free(A);free(O);free(BM);}
double uval(int wi,int kind,const double*p,double tau){Fh*k=&K[wi][kind];int i=cell(k,p[0],p[1],p[2]);if(i<0)return -300;int t=(int)lround(tau/DT);if(t<0)t=0;if(t>=k->nt)t=k->nt-1;return k->U[(size_t)k->w*k->h*k->ny*t+i];}
static Tr DD[4];static const int DL[4]={120,320,320,50};
static int newp(Tr*k,const double*p){if(k->np==k->cap){k->cap=k->cap?2*k->cap:4096;k->P=realloc(k->P,k->cap*sizeof(Pose));}Pose*q=k->P+k->np;memcpy(q->p,p,24);q->ex=0;return k->np++;}
static void expand(Tr*T,Fh*k,int id){double p[3];memcpy(p,T->P[id].p,24);int c[3];short a[3];for(int o=0;o<3;o++){double s[3]={p[0],p[1],p[2]};int n=walk(s,o,k->seg,k->R,k->turn);a[o]=n;c[o]=newp(T,s);}Pose*q=T->P+id;memcpy(q->ch,c,12);memcpy(q->n,a,6);q->ex=1;}
static inline int cl(int a,int b){return a<0?0:a>b?b:a;}
#define RD(t) ((x.pend&&(t)>1?4:0)+4*(r?cl((t)-2,15+n):n?cl((t)-18,n-1):0))
typedef struct{uint32_t S;int t0;int t[4],id[4];int dt[4],di[4];float v[4];int pend;float sc;short act,n;}Nd;
static uint32_t JA[129],JC[129];static uint32_t jmp(uint32_t s,int n){while(n>128){s=s*JA[128]+JC[128];n-=128;}return s*JA[n]+JC[n];}
static int cmp(const void*a,const void*b){float x=((Nd*)a)->sc,y=((Nd*)b)->sc;return x<y?-1:x>y;}
int plan(int nw,const int*kind,const int*tt,const double*ps,const int*tend,const double*wt,int T0,uint32_t seed,int W,int H,int nmax,double lamr,double lamn,double movepen,double*best,int nd,const int*dtt,const double*dps,int pend,int ban){
 if(!JA[0]){JA[0]=1;JC[0]=0;for(int i=1;i<129;i++){JA[i]=JA[i-1]*0x343FD;JC[i]=JC[i-1]*0x343FD+0x269EC3;}}
 int no=2*nmax;Nd*A=malloc(sizeof(Nd)*W),*B=malloc(sizeof(Nd)*W*no);int na=1;memset(A,0,sizeof(Nd));A[0].S=seed;A[0].t0=T0;A[0].act=-1;A[0].pend=pend;
 for(int i=0;i<nw;i++){TT[i].np=0;double p[3]={ps[3*i],ps[3*i+1],ps[3*i+2]};A[0].id[i]=newp(TT+i,p);A[0].t[i]=tt[i];Fh*k=&K[i][kind[i]];A[0].v[i]=tt[i]<tend[i]?uval(i,kind[i],p,tend[i]-tt[i]):fin(k,p);if(tt[i]>=tend[i])A[0].t[i]=1<<30;}
 Fh dk;memset(&dk,0,sizeof dk);dk.seg=320;dk.R=90;dk.turn=.1;for(int i=0;i<4;i++)A[0].dt[i]=1<<30;for(int i=0;i<nd;i++){DD[i].np=0;double p[3]={dps[3*i],dps[3*i+1],dps[3*i+2]};A[0].di[i]=newp(DD+i,p);A[0].dt[i]=dtt[i];}
 for(int j=0;j<H;j++){int nb=0;for(int a=0;a<na;a++)for(int o=0;o<no;o++){if(j==0&&(ban>>o&1))continue;int r=o&1,n=o>>1;Nd x=A[a];int t0=x.t0,te=t0+16+n,done=0;if(j==0)x.act=o;
   for(;;){int bi=-1;for(int i=0;i<nw;i++)if(x.t[i]<=te&&(bi<0||x.t[i]<x.t[bi]))bi=i;int de=-1;for(int i=0;i<nd;i++)if(x.dt[i]<=te&&(de<0||x.dt[i]<x.dt[de]))de=i;if(de>=0&&bi>=0){if(x.t[bi]<=x.dt[de])de=-1;else bi=-1;}if(bi<0&&de<0)break;int t=de>=0?x.dt[de]:x.t[bi],d=t-t0;if(d<1)d=1;int m=RD(d);if(m<done)m=done;x.S=jmp(x.S,m-done);done=m;
     if(de>=0){x.S=x.S*0x343FD+0x269EC3;int q=(((x.S>>16)*400)>>16)/100;if(q==1){x.S=x.S*0x343FD+0x269EC3;int c=(((x.S>>16)*300)>>16)%3;Tr*T=DD+de;if(!T->P[x.di[de]].ex)expand(T,&dk,x.di[de]);int w=T->P[x.di[de]].n[c];x.di[de]=T->P[x.di[de]].ch[c];x.dt[de]=t+w+(w<320?120:0);}else x.dt[de]=t+DL[q];continue;}
     Fh*k=&K[bi][kind[bi]];Tr*T=TT+bi;int id=x.id[bi];
     x.S=x.S*0x343FD+0x269EC3;int nt;double*P;if((((x.S>>16)*200)>>16)<100){nt=t+k->idl;P=T->P[id].p;}
     else{x.S=x.S*0x343FD+0x269EC3;int c=(((x.S>>16)*300)>>16)%3;if(!T->P[id].ex)expand(T,k,id);int w=T->P[id].n[c];if(t+w>tend[bi]){double s[3];memcpy(s,T->P[id].p,24);walk(s,c,tend[bi]-t,k->R,k->turn);x.v[bi]=fin(k,s)-movepen;x.t[bi]=1<<30;x.id[bi]=newp(T,s);continue;}nt=t+w+(w<k->seg?k->idl:0);x.id[bi]=T->P[id].ch[c];P=T->P[x.id[bi]].p;}
     if(nt>=tend[bi]){x.v[bi]=fin(k,P);x.t[bi]=1<<30;}else{x.v[bi]=uval(bi,kind[bi],P,tend[bi]-nt);x.t[bi]=nt;}}
   x.S=jmp(x.S,RD(17+n)-done);x.pend=(r||n);x.t0=te;x.n+=r+(n<<8);x.sc=lamr*(x.n&255)+lamn*(x.n>>8);for(int i=0;i<nw;i++)x.sc-=wt[i]*x.v[i];B[nb++]=x;}
  qsort(B,nb,sizeof(Nd),cmp);na=0;static uint32_t hs[1<<18];static int hv[1<<18];static int hc=0;hc++;for(int i=0;i<nb&&na<W;i++){uint32_t h=(B[i].S*2654435761u^(uint32_t)B[i].t0*97u);uint32_t z=h>>14;int dup=0;for(;hv[z]==hc;z=(z+1)&((1<<18)-1))if(hs[z]==h){dup=1;break;}if(dup)continue;hv[z]=hc;hs[z]=h;A[na++]=B[i];}}
 int a=A[0].act;for(int i=0;i<nw;i++)best[i]=A[0].v[i];free(A);free(B);return a;}
