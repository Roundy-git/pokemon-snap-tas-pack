/* bit-exact cart simulator, Valley blocks 3..6 */
#include <time.h>
#include "snapkit/snapsim.c"
typedef struct{int start,kind;float v[6];}K; /* v: inv,time,ini,target,rate,trate */
static K KT[8][2][2][12];static int NK[8][2][2];static float NS[8];static int EV[8][2][16],NE[8][2];static uint32_t DD[8][2];
void addkey(int b,int j,int p,int start,int kind,float inv,float ini,float tar,float rate,float tr){K*k=&KT[b][j][p][NK[b][j][p]++];k->start=start;k->kind=kind;k->v[0]=inv;k->v[2]=ini;k->v[3]=tar;k->v[4]=rate;k->v[5]=tr;
 int i;for(i=0;i<NE[b][j];i++)if(EV[b][j][i]==start)return;EV[b][j][NE[b][j]++]=start;for(i=NE[b][j]-1;i>0&&EV[b][j][i]<EV[b][j][i-1];i--){int t=EV[b][j][i];EV[b][j][i]=EV[b][j][i-1];EV[b][j][i-1]=t;}}
void setb(int b,float ns,uint32_t d0,uint32_t d1){NS[b]=ns;DD[b][0]=d0;DD[b][1]=d1;}
typedef struct{int blk;float m,ms,sm,at,tl[2],t[2][2];int ev[2],ki[2][2];}C;
static float kv(const K*k,float t){if(k->kind==2)return k->v[2]+t*k->v[4];if(k->kind==1)return k->v[0]<=t?k->v[3]:k->v[2];
 float i=k->v[0],i2=i*i,t2=t*t,a18=i*t2,a14=t*t2*i2,a20=2.0f*a14*i,a22=3.0f*t2*i2,a24=a14-a18;
 return k->v[2]*((a20-a22)+1.0f)+k->v[3]*(a22-a20)+k->v[4]*((a24-a18)+t)+k->v[5]*a24;}
static void anim(C*c,float sp){int b=c->blk;for(int j=0;j<2;j++){
  if(c->ev[j]<0){c->tl[j]=-0.0f;c->ev[j]=0;}else c->tl[j]-=sp;
  while(c->tl[j]<=0&&c->ev[j]<NE[b][j]){int s=EV[b][j][c->ev[j]];for(int p=0;p<2;p++)for(int q=0;q<NK[b][j][p];q++)if(KT[b][j][p][q].start==s){c->ki[j][p]=q;c->t[j][p]=-c->tl[j]-sp;}
    int nx=c->ev[j]+1<NE[b][j]?EV[b][j][c->ev[j]+1]:100;c->tl[j]+=(float)(nx-s);c->ev[j]++;}
  for(int p=0;p<2;p++)c->t[j][p]+=sp;}
 }
float par(const C*c,int j){return kv(&KT[c->blk][j][0][c->ki[j][0]],c->t[j][0]);}
static float lerp(float a,float b,float t){return (b-a)*t+a;}
/* one step: uses ms from the last step, then speed sm set for this step */
void cstep(C*c,float sm,float lat){
 if(c->ms+c->m>1.0f){c->m=c->ms+c->m-1.0f;c->blk++;c->at=0;c->ev[0]=c->ev[1]=-1;anim(c,0);}else{c->m=c->ms+c->m;
 float sp=100.0f*c->m-c->at;c->at+=sp;anim(c,sp);}
 float s0=kv(&KT[c->blk][0][1][c->ki[0][1]],c->t[0][1]);
 float a=s0+(NS[c->blk]-s0)*c->m;c->ms=sm*a;c->sm=sm;}
int hitj(const C*c,int j){float p=par(c,j);if(p>1)p=1;if(p<0)p=0;uni(DD[c->blk][j],p,0);return ERR|SEG<<8;}
int sizec(){return sizeof(C);}
/* random dash schedules: up to 3 R intervals inside n steps, landing on line j level lv inside m window of block b at step n in [n0,n1] (parity pr or -1).
 r of step i sets sm used by step i+1 */
int psrch(const C*c0,float sr0,float sN,float sR,float lat,int seed,long it,int b,int j,int lv,double ms,double tol,int n0,int n1,int pr,int maxiv,int maxout,int*out){srand48(seed);int cnt=0;
 for(long k=0;k<it&&cnt<maxout;k++){int a[8];int niv=1+(int)(drand48()*maxiv);for(int i=0;i<2*niv;i++)a[i]=(int)(drand48()*n1);
  for(int i=1;i<2*niv;i++)for(int q=i;q>0&&a[q]<a[q-1];q--){int t=a[q];a[q]=a[q-1];a[q-1]=t;}
  C c=*c0;float s=sr0,pd=sN;for(int i=0;i<n1;i++){cstep(&c,s,lat);s=pd;int r=0;for(int q=0;q<niv;q++)if(i>=a[2*q]&&i<a[2*q+1])r=1;pd=r?sR:sN;
   if(c.blk>b||(c.blk==b&&c.m>ms+tol))break;if(c.blk==b&&c.m>ms-tol&&i+1>=n0&&(pr<0||((i+1)&1)==pr)){int h=hitj(&c,j);if((h&255)==lv){int*o=out+10*cnt++;o[0]=i+1;o[1]=niv;for(int q=0;q<2*niv;q++)o[2+q]=a[q]<i+1?a[q]:i+1;break;}}}}
 return cnt;}
static double PW=1.0;void setpw(double p){PW=p;}
static int mkiv(int*a,int niv,int lo,int hi){for(int i=0;i<2*niv;i++)a[i]=lo+(int)((hi-lo)*pow(drand48(),PW));for(int i=1;i<2*niv;i++)for(int q=i;q>0&&a[q]<a[q-1];q--){int t=a[q];a[q]=a[q-1];a[q-1]=t;}return niv;}
/* prefix up to s1 (1-2 dashes), then many tails (1-2 dashes) */
int psrch2(const C*c0,float sr0,float sN,float sR,float lat,int seed,long it,int b,int j,int lv,double ms,double tol,int n0,int n1,int s1,int tails,int maxout,int*out){srand48(seed);int cnt=0;
 for(long k=0;k<it&&cnt<maxout;k++){int a[8],d[8];int na=mkiv(a,1+(int)(drand48()*2),0,s1);C c1=*c0;float s=sr0,pd=sN;
  for(int i=0;i<s1;i++){cstep(&c1,s,lat);s=pd;int r=0;for(int q=0;q<na;q++)if(i>=a[2*q]&&i<a[2*q+1])r=1;pd=r?sR:sN;}
  for(int t=0;t<tails&&cnt<maxout;t++){C c=c1;float s_=s,p_=pd;int nd=mkiv(d,1+(int)(drand48()*2),s1,n1);
   for(int i=s1;i<n1;i++){cstep(&c,s_,lat);s_=p_;int r=0;for(int q=0;q<nd;q++)if(i>=d[2*q]&&i<d[2*q+1])r=1;p_=r?sR:sN;
    if(c.blk>b||(c.blk==b&&c.m>ms+tol))break;if(c.blk==b&&c.m>ms-tol&&i+1>=n0){int h=hitj(&c,j);if((h&255)==lv){int*o=out+10*cnt++;o[0]=i+1;o[1]=na+nd;int z=2;for(int q=0;q<2*na;q++)o[z++]=a[q];for(int q=0;q<2*nd;q++)o[z++]=d[q]<i+1?d[q]:i+1;break;}}}}}
 return cnt;}
/* aimed search: random dashes, then one dash whose end is solved so the cart arrives at step nt */
int psrch3(const C*c0,float sr0,float sN,float sR,float lat,int seed,double secs,int b,int j,int lv,double ms,double tol,int n0,int n1,int maxout,int*out){srand48(seed);int cnt=0;static float V[2][4001];
 {C c=*c0;float g[4000];int gb[4000];int n=0;while(n<3990&&!(c.blk>b||(c.blk==b&&c.m>=ms))){cstep(&c,sN,lat);g[n]=c.m;gb[n]=c.blk;n++;}
  for(int bb=0;bb<2;bb++){int k=0;for(int i=0;i<=4000;i++){float m=i/4000.f;while(k<n&&(gb[k]<b-1+bb||(gb[k]==b-1+bb&&g[k]<m)))k++;V[bb][i]=n-k;}}}
 long t0=clock();
 while(cnt<maxout&&(clock()-t0)/1e6<secs){for(int rep=0;rep<200&&cnt<maxout;rep++){int a[8];int na=1+(drand48()<.5);a[0]=30+(int)(drand48()*85);a[1]=a[0]+8+(int)(drand48()*110);if(na>1){a[2]=a[1]+3+(int)(drand48()*60);a[3]=a[2]+4+(int)(drand48()*60);}int nt=n0+(int)(drand48()*(n1-n0+1));int d0=(na?a[2*na-1]:0)+(int)(drand48()*(n1*.8-(na?a[2*na-1]:0)));int d1=-1;
  C c=*c0;float s=sr0,pd=sN;for(int i=0;i<n1+1;i++){cstep(&c,s,lat);s=pd;int r=0;for(int q=0;q<na;q++)if(i>=a[2*q]&&i<a[2*q+1])r=1;
    if(i>=d0&&d1<0){float w=c.blk==b?V[1][(int)(c.m*4000)]:c.blk==b-1?V[0][(int)(c.m*4000)]:999;if(i+w<=nt)d1=i;else r=1;}
    pd=r?sR:sN;
    if(c.blk>b||(c.blk==b&&c.m>ms+tol))break;if(c.blk==b&&c.m>ms-tol&&i+1>=n0){int h=hitj(&c,j);if((h&255)==lv){int*o=out+10*cnt++;o[0]=i+1;int z=2;for(int q=0;q<2*na;q++)o[z++]=a[q];o[1]=na;if(d1<0)d1=i+1;if(d1>d0){o[z++]=d0;o[z++]=d1;o[1]++;}break;}}}}}
 return cnt;}
