/* apples and Pester Balls: ground, ceiling, scenery and Pokemon spheres. Included by cart.c */
static float nrm(float*v){ float m=sqrtf(v[0]*v[0]+v[1]*v[1]+v[2]*v[2]); if(m==0)return 0; float k=1.0f/m; v[0]*=k;v[1]*=k;v[2]*=k; return m; }
static float dt3(const float*a,const float*b){ return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]; }
static void refl(float*v,const float*d){ float k=(d[0]*v[0]+d[1]*v[1]+d[2]*v[2])*-2.0f; for(int i=0;i<3;i++)v[i]+=d[i]*k; }
static float vdir(float*d,const float*to,const float*from){ for(int i=0;i<3;i++)d[i]=to[i]-from[i]; return nrm(d); }
typedef struct{ float h,n[3]; int t; } Gr;
typedef struct{ float a,b,c; int k[2]; } HN; /* child: >0 node, <=0 leaf -k */
typedef struct{ float p[4]; float n[3]; int t; } HL;
static struct{ u32 m; const uint8_t*r; HN*n; HL*l; int*g; } HM[4];
static int hcell(const HN*N,int ix,int iz){ float x0=ix*.25f-128-.001f,z0=iz*.25f-128-.001f,x1=x0+.252f,z1=z0+.252f; int q=1; for(;;){ const HN*n=&N[q]; float lo=n->c+(n->a>0?n->a*x0:n->a*x1)+(n->b>0?n->b*z0:n->b*z1),hi=n->c+(n->a>0?n->a*x1:n->a*x0)+(n->b>0?n->b*z1:n->b*z0); float e=1e-4f*(fabsf(n->c)+1e-6f); int k; if(hi+e<=0)k=n->k[1]; else if(lo-e>0)k=n->k[0]; else return q; if(k<=0)return k==0?-1000000:k; q=k; } }
static int hbn(HN*N,HL*L,int*nn,int*nl,u32 q){ int me=(*nn)++; N[me].a=F(q);N[me].b=F(q+4);N[me].c=F(q+8); for(int e=0;e<2;e++){ u32 p=W(q+(e?0x18:0x14)),c=W(q+(e?0x10:0xc)); if(p){ HL*l=&L[*nl]; float a=F(p),b=F(p+4),d=F(p+8),h=F(p+12); l->p[0]=a;l->p[1]=b;l->p[2]=d;l->p[3]=h; float n[3]={a,b,d}; nrm(n); l->n[0]=n[0];l->n[1]=n[2];l->n[2]=n[1]; l->t=(W(p+16)>>8)&0xffffff; N[me].k[e]=-(*nl); (*nl)++; } else if(!c)N[me].k[e]=0; else N[me].k[e]=hbn(N,L,nn,nl,c); } return me; }
static int hmap(u32 map,const float*wp,float x,float z,Gr*g){ g->h=-9000;g->n[0]=g->n[2]=0;g->n[1]=1;g->t=-1; if(!map)return 0; x/=100.0f;z/=100.0f; x=x+wp[0];z=z+wp[2]; int s=0; while(s<4&&HM[s].n&&(HM[s].m!=map||HM[s].r!=R))s++; if(!HM[s].n){ HN*N=malloc(sizeof(HN)*200000); HL*L=malloc(sizeof(HL)*200000); int nn=1,nl=1; hbn(N,L,&nn,&nl,W(map+4)); HM[s].m=map;HM[s].r=R;HM[s].l=L;HM[s].g=calloc(1024*1024,4);HM[s].n=N; }
  const HN*N=HM[s].n; int q=1,ix=(int)((x+128)*4),iz=(int)((z+128)*4); if(x>-127&&z>-127&&ix<1024&&iz<1024){ int*c=&HM[s].g[ix*1024+iz]; if(!*c)*c=hcell(N,ix,iz); q=*c; if(q==-1000000)q=0; } while(q>0){ const HN*n=&N[q]; q=n->k[n->a*x+n->b*z+n->c<=0.0f]; }
  if(!q){ g->h=(0.0f-wp[1])*100.0f; return 1; } const HL*l=&HM[s].l[-q]; float h=l->p[2]==0?0:-(l->p[0]*x+l->p[1]*z+l->p[3])/l->p[2]; g->n[0]=l->n[0];g->n[1]=l->n[1];g->n[2]=l->n[2]; g->t=l->t; h-=wp[1]; g->h=h*100.0f; return 1; }
int ground(const Course*C,int blk,float x,float z,Gr*g){ R=C->ram; return hmap(W(0x800E6B30),C->b[blk].wp,x,z,g); }
int ceiling(const Course*C,int blk,float x,float z,Gr*g){ R=C->ram; u32 m=W(0x800E6B34); return m?hmap(m,C->b[blk].wp,x,z,g):0; }
/* ---- scenery ---- */
typedef float M4[4][4];
static void tp(const M4 m,float*v,int w){ float t[3]; for(int i=0;i<3;i++){t[i]=v[0]*m[0][i]+v[1]*m[1][i]+v[2]*m[2][i]; if(w)t[i]=t[i]+m[3][i];} memcpy(v,t,12); }
static void mm(M4 o,const M4 a,const M4 b){ M4 t; for(int i=0;i<4;i++)for(int j=0;j<4;j++){ float s=0; for(int k=0;k<4;k++)s+=a[i][k]*b[k][j]; t[i][j]=s; } memcpy(o,t,sizeof(M4)); }
static void idm(M4 m){ memset(m,0,sizeof(M4)); for(int i=0;i<4;i++)m[i][i]=1; }
static void mkm(M4 m,M4 v,const float*s,const float*r,const float*t){ M4 a,b; idm(m);idm(v); for(int i=0;i<3;i++){m[i][i]=s[i];v[i][i]=1.0f/s[i];}
  for(int x=0;x<3;x++){ float si=sf(r[x]),co=cf(r[x]); int p=(x+1)%3,q=(x+2)%3; idm(a); a[p][p]=a[q][q]=co; a[p][q]=si; a[q][p]=-si; mm(m,m,a); for(int i=0;i<4;i++)for(int j=0;j<4;j++)b[i][j]=a[j][i]; mm(v,b,v); }
  idm(a); for(int i=0;i<3;i++)a[3][i]=t[i]; mm(m,m,a); for(int i=0;i<3;i++)a[3][i]=-t[i]; mm(v,a,v); }
static int bx(const float*p,const float*v,const float*e,float*op,float*ov){ float d[3]={v[0],v[1],v[2]},time=0,mn=3.4028235e38f,t; int dir=0; float sp=nrm(d);
  for(int i=0;i<3;i++){ if(d[i]<-0.0001f){ t=(-e[i]-p[i])/d[i]; if(t<time)return 0; if(t<=mn)mn=t; t=(e[i]-p[i])/d[i]; if(t>=time){dir=2*i+2; if(t>mn)return 0; time=t;} }
    else if(d[i]>0.0001f){ t=(e[i]-p[i])/d[i]; if(t<time)return 0; if(t<=mn)mn=t; t=(-e[i]-p[i])/d[i]; if(t>=time){dir=2*i+1; if(t>mn)return 0; time=t;} } else if(p[i]<-e[i]||p[i]>e[i])return 0; }
  if(time<0.0001f||dir<=0||!(time<sp))return 0; float n[3]={0,0,0}; n[(dir-1)/2]=dir&1?-1:1; for(int i=0;i<3;i++){op[i]=d[i]*time+p[i];ov[i]=d[i];} refl(ov,n); sp*=0.7f; for(int i=0;i<3;i++)ov[i]*=sp; return 1; }
static int sph(const float*p,const float*v,float r,float*op,float*ov){ memcpy(ov,v,12); float sp=nrm(ov),c[3]={0.0f-p[0],0.0f-p[1],0.0f-p[2]},q=dt3(c,c),k=dt3(c,ov); if(q>=r*r||k<0.0001f)return 0; float o=sqrtf(k)+(r*r-q); if(!(o>0.0001f))return 0; float d=k-sqrtf(o); if(!(d<sp))return 0; d-=12.0f; if(d<0)d=0; for(int i=0;i<3;i++)op[i]=p[i]+d*ov[i]; d=sp-d; float n[3]; memcpy(n,op,12); nrm(n); sp*=0.7f; refl(ov,n); for(int i=0;i<3;i++)op[i]+=d*ov[i]; for(int i=0;i<3;i++)ov[i]*=sp; return 1; }
static int cyl(const float*p,const float*v,float r,float hh,int cone,float*op,float*ov){ float d[3]; memcpy(d,v,12); float sp=nrm(d),t; memcpy(ov,d,12);
  if(!cone){ float a=d[0]*d[0]+d[2]*d[2]; if(!(a>0.0001f))return 0; float k=p[0]*d[0]+p[2]*d[2],k2=k*k,u=p[0]*p[0]+p[2]*p[2]-r*r,f=a*u; if(!(f<=k2))return 0; t=(-k-sqrtf(k2-f))/a; if(!(t>0.0001f&&fabsf(t*d[1]+p[1])<=hh&&t<sp))return 0; }
  else { float a=d[0]*d[0]+d[2]*d[2]-d[1]*d[1],k=d[0]*p[0]+d[2]*p[2]-d[1]*p[1],q=p[0]*p[0]+p[2]*p[2]-p[1]*p[1]; if(fabsf(a)<0.0001f||!(a*q<=k*k))return 0; t=(-k-sqrtf(k*k-a*q))/a; if(!(t>0.0001f))return 0; float y=t*d[1]+p[1]; if(!(y>=0&&y<=hh&&t<sp))return 0; }
  for(int i=0;i<3;i++)op[i]=p[i]+t*d[i]; float n[3]={op[0],0,op[2]}; nrm(n); refl(ov,n); sp*=0.7f; for(int i=0;i<3;i++)ov[i]*=sp; return 1; }
static void rm(u32 a,M4 m){ for(int i=0;i<4;i++)for(int j=0;j<4;j++)m[i][j]=F(a+16*i+4*j); }
static int scenery(const Course*C,int blk,const float*p,const float*v,float*op,float*ov){ u32 cm=W(0x800E6B40); if(!cm)return -1; const float*wp=C->b[blk].wp;
  for(int j=-1;j<=1;j++){ int b=blk+j; if(b<0||b>=C->nb)continue; u32 o=W(C->b[b].desc+0x20); if(!o)continue; for(;(s32)W(o)!=-1;o+=0x28){ s32 id=W(o); for(int i=0;i<100;i++){ u32 c=cm+12*i; if((s32)W(c)==-1)break; u32 cl=W(c+4); if(!cl||(s32)W(c)!=id)continue;
        float op3[3],sc[3],P[3],V[3]; for(int k=0;k<3;k++){op3[k]=F(o+4+4*k)+(C->b[b].wp[k]-wp[k]);P[k]=p[k]/100.0f;V[k]=v[k]/100.0f;} float sx;
        { u32 q=cl,root=0; int md=100; for(;W(q)!=18;q+=0x2c){ u32 h=W(q+4); if(h&&(s32)W(q)<md&&(W(h)>>24)==1){root=q;md=W(q);} } if(!root)continue; float g=F(c+8); if(g>0)sc[0]=sc[1]=sc[2]=g; else for(int k=0;k<3;k++)sc[k]=F(o+0x1c+4*k); sx=sc[0];
          float rad=F(W(root+4)+0x84)*F(root+0x20)*sx,a=P[0]-op3[0],e=P[2]-op3[2]; if(!(a*a+e*e<rad*rad))continue;
          float sp=nrm(V); if(fabsf(sp)<0.1f)sp=0.1f; for(int k=0;k<3;k++)V[k]*=sp; float ro[3]={F(o+0x10),F(o+0x14),F(o+0x18)}; M4 m,im; mkm(m,im,sc,ro,op3); tp(im,P,1); tp(im,V,0);
          for(q=cl;W(q)!=18;q+=0x2c){ u32 h=W(q+4); if(q==root||!h)continue; M4 lg,gl; rm(h+4,lg); rm(h+0x44,gl); float ip[3],iv[3]; memcpy(ip,P,12); memcpy(iv,V,12); tp(gl,ip,1); tp(gl,iv,0); float gs=sqrtf(dt3(V,V)),k=gs/sqrtf(dt3(iv,iv)); int ty=W(h)>>24,hit=0; float a4=F(h+0x84),a8=F(h+0x88);
            if(ty==1)hit=sph(ip,iv,a4,op,ov); else if(ty==3)hit=cyl(ip,iv,a4,a8*0.5f,0,op,ov); else if(ty==2)hit=cyl(ip,iv,a4,a8*0.5f,1,op,ov); else if(ty==4){ float e3[3]={a4,a8,F(h+0x8c)}; hit=bx(ip,iv,e3,op,ov); }
            if(hit){ float os=sqrtf(dt3(ov,ov)); tp(lg,op,1); tp(lg,ov,0); nrm(ov); for(int z=0;z<3;z++)ov[z]*=os*k; tp(m,op,1); tp(m,ov,0); for(int z=0;z<3;z++){op[z]*=100.0f;ov[z]*=100.0f;} return id<0?0:id; } } } } } }
  return -1; }
/* ---- items ---- */
typedef struct{ float pos[3],vel[3],prev[3],rest; int kind,state,hit; } It;       /* kind 0xA3 apple, 0xA2 ball; state 1 flying, 2 lying still, 0 gone */
int sizeit(void){ return sizeof(It); }
void itnew(const S*s,int kind,It*t){ memset(t,0,sizeof*t); for(int k=0;k<3;k++){t->pos[k]=s->te[k];t->vel[k]=s->tgt[k]-s->te[k];} t->vel[1]=s->tgt[1]-s->te[1]+100.0f; nrm(t->vel); for(int k=0;k<3;k++){t->vel[k]*=50.0f;t->vel[k]+=s->vel[k];} t->kind=kind; t->state=1; }
void itshift(const Course*C,int blk,It*t){ for(int k=0;k<3;k++){ float d=(C->b[blk].wp[k]-C->b[blk+1].wp[k])*100.0f; t->pos[k]+=d; t->prev[k]+=d; } }
static float fact(int t,int ceil){ switch(t){ case 0x4c7f00:case 0x996666:case 0xff9919:case 0xb2997f:return .2f; case 0x331919:case 0x193333:return ceil?.2f:.3f; case 0x4c1900:case 0x4c4c33:case 0x7f4c00:case 0x7f667f:case 0x7f7f7f:case 0xff7fb2:case 0x7f6633:return .3f; } return 0; }
static int oob(const float*p){ for(int i=0;i<3;i++)if(p[i]<=-10000||p[i]>=10000)return 1; return 0; }
/* one step. sph: n spheres (x,y,z,r) of Pokemon that can be hit. Returns 0 nothing, 1 ground, 2 ceiling, 3 scenery, 4+k Pokemon k, -1 came to rest or gone (after a contact: 1) */
int itstep(const Course*C,int blk,It*t,int n,const float*sp4){ R=C->ram; t->hit=0; float*p=t->pos,*v=t->vel,*q=t->prev; int ball=t->kind==0xA2; if(t->state==2){ if(t->rest<-500){ t->rest+=1; p[1]-=2; if(t->rest>=-941)t->state=0; return 0; } t->rest+=.5f; if(t->rest>(ball?60:170))t->state=0; return 0; } if(t->state!=1)return 0;
  if(oob(p)){t->state=0;return -1;} Gr g,c; ground(C,blk,p[0],p[2],&g); int hc=ceiling(C,blk,p[0],p[2],&c);
  if(hc&&p[1]>c.h){ float u[3]; memcpy(u,v,12);
    if(p[1]<=g.h){ float s=nrm(u); ceiling(C,blk,q[0],q[2],&c); if(ball){t->state=2;return 2;} s*=fact(c.t,1); refl(u,c.n); for(int k=0;k<3;k++){v[k]=u[k]*s;p[k]=q[k]+v[k];} return 2; }
    float a[3],b[3],m[3]={0,0,0},o[3]; memcpy(a,q,12);memcpy(b,p,12);memcpy(o,p,12); float d=sqrtf((b[0]-a[0])*(b[0]-a[0])+(b[2]-a[2])*(b[2]-a[2])); for(int i=0;i<100;i++){ for(int k=0;k<3;k++)m[k]=(a[k]+b[k])*0.5f; d*=0.5f; if(d<=1.0f)break; ceiling(C,blk,m[0],m[2],&c); if(m[1]>c.h)memcpy(b,m,12); else memcpy(a,m,12); }
    memcpy(p,m,12); float up=p[1]-c.h,s=nrm(u),ns=dt3(c.n,u); if(fabsf(ns)>0.001f){ float k=-(c.n[1]*up)/ns; for(int i=0;i<3;i++)p[i]+=u[i]*k; } for(int i=0;i<3;i++)p[i]+=c.n[i]*12.0f; refl(u,c.n); if(ball){t->state=2;return 2;} s*=fact(c.t,1); for(int k=0;k<3;k++){v[k]=u[k]*s;p[k]+=v[k]*0.5f; p[k]=q[k]+p[k]-o[k];} return 2; }
  float d=fabsf(p[1]-g.h);
  if((d>0.375f&&p[1]<g.h)||d<=0.375f){ if(d>0.375f){ float a[3],b[3]; memcpy(a,q,12);memcpy(q,p,12);memcpy(b,p,12); int i=16; while(i--){ for(int k=0;k<3;k++)p[k]=(float)((a[k]+b[k])*0.5); ground(C,blk,p[0],p[2],&g); if(fabsf(p[1]-g.h)<=0.375f){p[1]=g.h;break;} if(p[1]<g.h)memcpy(b,p,12); else memcpy(a,p,12); } if(i<0)p[1]=g.h; } else memcpy(q,p,12);
    if(oob(p)){t->state=0;return -1;} p[1]=g.h+12.0f; float u[3]; memcpy(u,v,12); float s=nrm(u); refl(u,g.n); if(ball){t->state=2;return 1;} t->hit=g.t;
    switch(g.t){ case 0xff00:case 0xff4c19:case 0x19ff:case 0x7f66:case 0x337fb2:case 0x4ccccc: t->state=2; t->rest=-1000; return 1; case 0xff0000: t->state=0; return 1; } s*=fact(g.t,0);
    if(s<13.0f&&g.n[1]<0.866&&g.n[0]*g.n[0]+g.n[2]*g.n[2]<6.5f*6.5f)s=13.0f; if(s<13.0f){t->state=2;return 1;} for(int k=0;k<3;k++){v[k]=u[k]*s;p[k]+=v[k]*0.5f;} if(oob(p))t->state=0; return 1; }
  memcpy(q,p,12); float h[3]={v[0]*0.5f,v[1]*0.5f,v[2]*0.5f},op[3],ov[3]; int id=scenery(C,blk,p,h,op,ov); if(id>=0){ t->hit=id; if(ball){t->state=2;return 3;} memcpy(v,ov,12);memcpy(p,op,12); return 3; }
  float u[3]; memcpy(u,h,12); float sp=nrm(u),best=sp; int bk=-1; for(int k=0;k<n;k++){ const float*c4=sp4+4*k; float w[3],d5=vdir(w,c4,p),f2=dt3(w,u)*d5; if(f2>0){ float x=d5*d5-f2*f2; if(c4[3]*c4[3]<x)continue; float f=f2-sqrtf(c4[3]*c4[3]-x); if(f<best){best=f;bk=k;} } }
  if(bk>=0){ float a[3],w[3],z[3]; for(int k=0;k<3;k++)a[k]=p[k]+best*u[k]; vdir(w,a,sp4+4*bk); refl(u,w); for(int k=0;k<3;k++)u[k]=u[k]*sp*0.5f; u[1]-=0.6f; memcpy(z,u,12); if(nrm(z)<10.0f)for(int k=0;k<3;k++)u[k]=w[k]*10.0f; if(ball)t->state=2; for(int k=0;k<3;k++){v[k]=u[k];p[k]=a[k]+v[k]*0.5f;} return 4+bk; }
  v[1]-=0.6f; for(int k=0;k<3;k++)p[k]+=v[k]*0.5f; return 0; }
/* whole flight with fixed spheres; out: x,y,z,event per step. Block change is not included */
int flight(const Course*C,int blk,It*t,int n,const float*sp4,int nmax,float*out){ int i; for(i=0;i<nmax&&t->state==1;i++){ int e=itstep(C,blk,t,n,sp4); out[4*i]=t->pos[0];out[4*i+1]=t->pos[1];out[4*i+2]=t->pos[2];out[4*i+3]=e; } return i; }
/* where a throw lands for every crosshair spot (rx -60..60, ry -90..20) from this state. out[rx+60][ry+90] = x,y,z of the n-th ground contact, step count, 1 lands / 0 gone */
void landings(const Course*C,const S*s0,int kind,int contact,int a,int b,float*out){ R=C->ram; S s=*s0; for(int rx=a;rx<b;rx++)for(int ry=-90;ry<=20;ry++){ s.rx=rx;s.ry=ry; aim(&s); It t; for(int k=0;k<3;k++)s.te[k]=s.eye[k]; itnew(&s,kind,&t); float*o=out+5*((rx+60)*111+ry+90); int c=0,i; o[3]=o[4]=0; for(i=1;i<600&&t.state==1;i++){ int e=itstep(C,s.blk,&t,0,0); if(e==1&&++c==contact){ o[4]=1; break; } } for(int k=0;k<3;k++)o[k]=t.pos[k]; o[3]=i; } }
