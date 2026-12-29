#include "sim.c"
#define NC 21
double MARG=250.5,RC=.215;
static double*RE,*RH,*RR;static int nP;
void setr(double*e,double*h,double*r,int n){RE=e;RH=h;RR=r;nP=n;}
static void eyeat(double p,double c,double*o){double f=(p-.102)*1000,g=c*20;int i=(int)f,j=(int)g;if(i<0)i=0;if(i>nP-2)i=nP-2;if(j<0)j=0;if(j>19)j=19;f-=i;g-=j;if(f>1)f=1;for(int k=0;k<3;k++){double*a=RE+3*(i*NC+j);o[k]=(a[k]*(1-g)+a[3+k]*g)*(1-f)+(a[3*NC+k]*(1-g)+a[3*NC+3+k]*g)*f;}}
static double tab(double*t,double p){double f=(p-.102)*1000;int i=(int)f;if(i<0)i=0;if(i>nP-2)i=nP-2;f-=i;if(f>1)f=1;return t[i]*(1-f)+t[i+1]*f;}
/* st: p,c,view,ret ; s0 as before(8*3), lead ; legs: nl * {t_throw, yaw, pit, slack}; last leg = photo aim (t=big). 
   out[N][18], cart[N][6]=eye,p,c,cross ; apo[na][5]; returns steps */
int sim3(double*st,double*s0,int lead,double*leg,int na,int N,double*out,double*cart,double*apo,int*J,int*ar,int*ld,int*fl){
 S s[3];double A[3][2],D[3][2],F[3]={0};int n,i,j,c=0,cur=0,apn[8];double p=st[0],cc=st[1],v=st[2],r=st[3],E[3],pe[3];int seen=0;fl[0]=fl[1]=fl[2]=0;
 for(i=0;i<3;i++){double*q=s0+8*i;s[i].x=q[0];s[i].z=q[1];s[i].y=q[2];s[i].a=(int)q[3];s[i].t=q[4];s[i].st=(int)q[5];A[i][0]=D[i][0]=q[6];A[i][1]=D[i][1]=q[7];J[i]=ar[i]=-1;if(s[i].st==4||s[i].st==5){J[i]=0;if(s[i].st==5){ar[i]=0;c++;}}}
 for(i=0;i<8;i++)apn[i]=1<<30;eyeat(p,cc,pe);
 for(n=0;n<N;n++){
  double H_=tab(RH,p),x=v+r;p+=tab(RR,p)*(1+.25*cos(v-H_));cc+=.005*sin(H_-v);cc=cc<0?0:cc>1?1:cc;eyeat(p,cc,E);
  double tg=leg[4*cur+1],dx=wr(tg-x),need=fabs(dx)/.0225+10,tl=leg[4*cur]-n;
  if(cur==na||tl<=need+leg[4*cur+3]*(tl>need?1:1)){double q=dx>.0225?.0225:dx<-.0225?-.0225:dx;r+=q;if(r>RC){v+=r-RC;r=RC;}if(r<-RC){v+=r+RC;r=-RC;}}
  double*ct=cart+6*n;ct[0]=E[0];ct[1]=E[1];ct[2]=E[2];ct[3]=p;ct[4]=cc;ct[5]=v+r;
  if(cur<na&&leg[4*cur+2]>5&&n>=(int)leg[4*cur])cur++;
  else if(cur<na&&n>=(int)leg[4*cur]){double cv[3]={E[0]-pe[0],E[1]-pe[1],E[2]-pe[2]},o[8];if(fabs(wr(tg-v-r))>.03)return -2;if(!fly(E,tg,leg[4*cur+2],cv,o))return -1;apn[cur]=n+(int)o[0];apo[5*cur]=apn[cur];apo[5*cur+1]=o[1];apo[5*cur+2]=o[3];apo[5*cur+3]=o[5];apo[5*cur+4]=o[7];cur++;}
  pe[0]=E[0];pe[1]=E[1];pe[2]=E[2];
  for(j=0;j<na;j++)if(apn[j]==n){seen++;for(i=0;i<3;i++)if(s[i].st<4&&hypot(s[i].x-apo[5*j+1],s[i].z-apo[5*j+2])<598){A[i][0]=apo[5*j+3];A[i][1]=apo[5*j+4];s[i].st=1;s[i].a=0;s[i].t=0;}}
  for(i=0;i<3;i++){if(lead<0){for(j=0;j<3;j++)if(j!=i&&H(i,j)<300){if(lead<0)lead=i;J[j]=n;}}else if(i!=lead&&J[i]<0&&H(i,lead)<300)J[i]=n;}
  for(i=0;i<3;i++){S*q=s+i;q->t+=1;
   if(J[i]>=0&&q->st!=4&&q->st!=5){q->st=4;q->a=2;q->t=0;continue;}
   if(q->st<4){double e2=(q->x-E[0])*(q->x-E[0])+(q->z-E[2])*(q->z-E[2])+(E[1]-100)*(E[1]-100);if(e2<MARG*MARG){fl[i]=n+1;q->st=6;q->a=2;q->t=0;double w=atan2(q->x-E[0],q->z-E[2]);D[i][0]=sin(w);D[i][1]=cos(w);F[i]=1000-sqrt(e2);}}
   if(q->st==6){double X=q->x+5.28*D[i][0],Z=q->z+5.28*D[i][1],w=atan2(D[i][0],D[i][1]),d=wr(w-q->y);F[i]-=5.28;if(F[i]<0){q->st=0;q->a=1;q->t=0;}else if(gnd(X,Z)<-1e8){q->st=7;}else{q->x=X;q->z=Z;q->y+=d>.1?.1:d<-.1?-.1:d;}}
   else if(q->st==7){if(fmod(q->t,60)<1){q->st=0;q->a=1;q->t=0;}}
   else if(q->st==1||q->st==2){double w=atan2(A[i][0]-q->x,A[i][1]-q->z),d=wr(w-q->y);q->y+=d>.1?.1:d<-.1?-.1:d;
    if(q->st==1){if(fabs(d)<=.1){q->st=2;q->a=3;q->t=0;}}
    else{double X=q->x+2.64*sin(w),Z=q->z+2.64*cos(w);if(gnd(X,Z)<-1e8){q->st=0;q->a=1;}else{q->x=X;q->z=Z;if(hypot(A[i][0]-X,A[i][1]-Z)<=50){q->st=3;q->a=5;q->t=0;}}}}
   else if(q->st==4){S*l=s+lead;double w=atan2(l->x-q->x,l->z-q->z),d=wr(w-q->y);q->y+=d>.1?.1:d<-.1?-.1:d;
    if(hypot(l->x-q->x,l->z-q->z)<=11){q->st=5;ar[i]=n;c++;q->x=l->x;q->z=l->z;}else{q->x+=10.56*sin(w);q->z+=10.56*cos(w);}}
   else if(q->st==5){q->x=s[lead].x;q->z=s[lead].z;}}
  for(i=0;i<3;i++){double*o=out+18*n+6*i;o[0]=s[i].x;o[1]=s[i].z;o[2]=s[i].y;o[3]=s[i].a;o[4]=s[i].t;o[5]=s[i].st;}
  if(c==2){n++;break;}}
 *ld=lead;return n;}
