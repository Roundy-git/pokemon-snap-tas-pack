#include <math.h>
static double*GH;static int*GT;static int nz,nx;static double x0,z0;
void setg(double*h,int*t,int a,int b,double c,double d){GH=h;GT=t;nz=a;nx=b;x0=c;z0=d;}
double gnd(double x,double z){double i=(z-z0)/20,j=(x-x0)/20;int a=(int)i,b=(int)j;if(i<0||j<0||a>=nz-1||b>=nx-1)return -1e9;
 if(GT[(int)rint(i)*nx+(int)rint(j)]==0x7f6633)return -1e9;double f=i-a,g=j-b;
 return (GH[a*nx+b]*(1-g)+GH[a*nx+b+1]*g)*(1-f)+(GH[(a+1)*nx+b]*(1-g)+GH[(a+1)*nx+b+1]*g)*f;}
static double wr(double a){return remainder(a,2*M_PI);}
#define H(a,b) hypot(s[a].x-s[b].x,s[a].z-s[b].z)
typedef struct{double x,z,y,t;int a,st;}S; /*anim 0 move1 idle2 pulse3 run5 react; st 0idle 1turn 2run 3with 4fly 5up*/
/* P[9] start; ap[3*na]=x,z,step. out[N][3][6]; J[3], ar[3]; returns steps */
int sim(double*P,double*ap,int na,int N,double*out,int*J,int*ar,int*ld){S s[3];double A[3][2]={{0}};int lead=-1,n,i,j,c=0;
 for(i=0;i<3;i++){s[i].x=P[3*i];s[i].z=P[3*i+1];s[i].y=P[3*i+2];s[i].t=0;s[i].a=1;s[i].st=0;J[i]=ar[i]=-1;}
 for(n=0;n<N;n++){
  for(j=0;j<na;j++)if((int)ap[3*j+2]==n)for(i=0;i<3;i++)if(s[i].st<4&&hypot(s[i].x-ap[3*j],s[i].z-ap[3*j+1])<590){A[i][0]=ap[3*j];A[i][1]=ap[3*j+1];s[i].st=1;s[i].a=0;s[i].t=0;}
  for(i=0;i<3;i++){
   if(lead<0){for(j=0;j<3;j++)if(j!=i&&H(i,j)<300){if(lead<0)lead=i;J[j]=n;}}
   else if(i!=lead&&J[i]<0&&H(i,lead)<300)J[i]=n;}
  for(i=0;i<3;i++){S*q=s+i;q->t+=1;
   if(J[i]>=0&&q->st<4){q->st=4;q->a=2;q->t=0;continue;}
   if(q->st==1||q->st==2){double w=atan2(A[i][0]-q->x,A[i][1]-q->z),d=wr(w-q->y);q->y+=d>.1?.1:d<-.1?-.1:d;
    if(q->st==1){if(fabs(d)<=.1){q->st=2;q->a=3;q->t=0;}}
    else{double X=q->x+2.64*sin(q->y),Z=q->z+2.64*cos(q->y);if(gnd(X,Z)<-1e8){q->st=0;q->a=1;}else{q->x=X;q->z=Z;if(hypot(A[i][0]-X,A[i][1]-Z)<=50){q->st=3;q->a=5;q->t=0;}}}}
   else if(q->st==4){S*l=s+lead;double w=atan2(l->x-q->x,l->z-q->z),d=wr(w-q->y);q->y+=d>.1?.1:d<-.1?-.1:d;
    if(hypot(l->x-q->x,l->z-q->z)<=11){q->st=5;ar[i]=n;c++;q->x=l->x;q->z=l->z;}else{q->x+=10.56*sin(q->y);q->z+=10.56*cos(q->y);}}
   else if(q->st==5){q->x=s[lead].x;q->z=s[lead].z;}}
  for(i=0;i<3;i++){double*o=out+18*n+6*i;o[0]=s[i].x;o[1]=s[i].z;o[2]=s[i].y;o[3]=s[i].a;o[4]=s[i].t;o[5]=s[i].st;}
  if(c==2){n++;break;}}
 *ld=lead;return n;}
static double g2(double x,double z){double i=(z-z0)/20,j=(x-x0)/20;int a=(int)i,b=(int)j;if(i<0||j<0||a>=nz-1||b>=nx-1)return -1e9;double f=i-a,g=j-b;
 return (GH[a*nx+b]*(1-g)+GH[a*nx+b+1]*g)*(1-f)+(GH[(a+1)*nx+b]*(1-g)+GH[(a+1)*nx+b+1]*g)*f;}
/* throw: eye, aim yaw, pitch(up+), cart velocity. o: n1,x1,y1,z1,n2,x2,y2,z2 ; returns 1 ok */
int fly(double*e,double yaw,double pit,double*cv,double*o){double t[3]={1870*cos(pit)*sin(yaw),1870*sin(pit)+100,1870*cos(pit)*cos(yaw)},n=sqrt(t[0]*t[0]+t[1]*t[1]+t[2]*t[2]);
 double v[3],x[3];int i,k,f=0;for(k=0;k<3;k++){v[k]=t[k]/n*25+cv[k];x[k]=e[k];}
 for(i=1;i<300;i++){double p[3]={x[0],x[1],x[2]};v[1]-=.3;for(k=0;k<3;k++)x[k]+=v[k];double G=g2(x[0],x[2]);if(G<-1e8)return 0;
  if(x[1]<=G){double a=0,b=1,m;for(k=0;k<16;k++){m=(a+b)/2;double q=g2(p[0]+(x[0]-p[0])*m,p[2]+(x[2]-p[2])*m);if(p[1]+(x[1]-p[1])*m<q)b=m;else a=m;}
   for(k=0;k<3;k++)x[k]=p[k]+(x[k]-p[k])*a;G=g2(x[0],x[2]);if(!f){f=1;o[0]=i;o[1]=x[0];o[2]=x[1];o[3]=x[2];}
   double nn[3]={-(g2(x[0]+5,x[2])-G)/5,1,-(g2(x[0],x[2]+5)-G)/5},l=sqrt(nn[0]*nn[0]+1+nn[2]*nn[2]),s=2*sqrt(v[0]*v[0]+v[1]*v[1]+v[2]*v[2]),d=0;for(k=0;k<3;k++){nn[k]/=l;v[k]/=s/2;d+=nn[k]*v[k];}
   s*=.3;x[1]=G+12;if(s<13){o[4]=i;for(k=0;k<3;k++)o[5+k]=x[k];return 1;}
   for(k=0;k<3;k++){v[k]=(v[k]-2*d*nn[k])*s/2;x[k]+=v[k];}}}
 return 0;}
/* sim2: like sim but s0[i]={x,z,yaw,anim,t,st,ax,az}, lead0; ap = {n_contact, xc,zc, xr,zr} */
int sim2(double*s0,int lead,double*ap,int na,int N,double*cart,double*out,int*J,int*ar,int*ld,int*scare){S s[3];double A[3][2];int n,i,j,c=0;*scare=0;
 for(i=0;i<3;i++){double*q=s0+8*i;s[i].x=q[0];s[i].z=q[1];s[i].y=q[2];s[i].a=(int)q[3];s[i].t=q[4];s[i].st=(int)q[5];A[i][0]=q[6];A[i][1]=q[7];J[i]=ar[i]=-1;if(s[i].st>=4){J[i]=0;if(s[i].st==5){ar[i]=0;c++;}}}
 for(n=0;n<N;n++){
  for(j=0;j<na;j++)if((int)ap[5*j]==n)for(i=0;i<3;i++)if(s[i].st<4&&hypot(s[i].x-ap[5*j+1],s[i].z-ap[5*j+2])<598){A[i][0]=ap[5*j+3];A[i][1]=ap[5*j+4];s[i].st=1;s[i].a=0;s[i].t=0;}
  for(i=0;i<3;i++){
   if(lead<0){for(j=0;j<3;j++)if(j!=i&&H(i,j)<300){if(lead<0)lead=i;J[j]=n;}}
   else if(i!=lead&&J[i]<0&&H(i,lead)<300)J[i]=n;}
  for(i=0;i<3;i++){S*q=s+i;q->t+=1;
   if(J[i]>=0&&q->st<4){q->st=4;q->a=2;q->t=0;continue;}
   if(q->st<4){double e2=(q->x-cart[3*n])*(q->x-cart[3*n])+(q->z-cart[3*n+2])*(q->z-cart[3*n+2])+(cart[3*n+1]-100)*(cart[3*n+1]-100);if(e2<251.*251.&&!*scare)*scare=n+1;}
   if(q->st==1||q->st==2){double w=atan2(A[i][0]-q->x,A[i][1]-q->z),d=wr(w-q->y);q->y+=d>.1?.1:d<-.1?-.1:d;
    if(q->st==1){if(fabs(d)<=.1){q->st=2;q->a=3;q->t=0;}}
    else{double X=q->x+2.64*sin(q->y),Z=q->z+2.64*cos(q->y);if(gnd(X,Z)<-1e8){q->st=0;q->a=1;}else{q->x=X;q->z=Z;if(hypot(A[i][0]-X,A[i][1]-Z)<=50){q->st=3;q->a=5;q->t=0;}}}}
   else if(q->st==4){S*l=s+lead;double w=atan2(l->x-q->x,l->z-q->z),d=wr(w-q->y);q->y+=d>.1?.1:d<-.1?-.1:d;
    if(hypot(l->x-q->x,l->z-q->z)<=11){q->st=5;ar[i]=n;c++;q->x=l->x;q->z=l->z;}else{q->x+=10.56*sin(q->y);q->z+=10.56*cos(q->y);}}
   else if(q->st==5){q->x=s[lead].x;q->z=s[lead].z;}}
  for(i=0;i<3;i++){double*o=out+18*n+6*i;o[0]=s[i].x;o[1]=s[i].z;o[2]=s[i].y;o[3]=s[i].a;o[4]=s[i].t;o[5]=s[i].st;}
  if(c==2){n++;break;}}
 *ld=lead;return n;}
