#include <math.h>
#include <stdlib.h>
/* E: ne*3, P: 3*L*3 ; returns top score per eye with its s1,s2,s3 */
static double bon(double d,double f){double v=2.1e8/(d*d);if(v>768)v=768;return f*1000*(.2+.8*(v-4)/764);}
static double main_(double d,double f){double v=2.1e8/(d*d);double s=v>768?1:v/768;/*size approx*/ return 2*(s*1000*f)+2000;}
void run(const double*E,int ne,const double*P,int L,int gmin12,int gmax12,int gm13,int step,double*out){
#pragma omp parallel for schedule(dynamic,8)
for(int e=0;e<ne;e++){const double*c=E+3*e;double*D=malloc(sizeof(double)*3*L*4);
 for(int k=0;k<3;k++)for(int i=0;i<L;i++){const double*p=P+3*(k*L+i);double x=p[0]-c[0],y=p[1]+20-c[1],z=p[2]-c[2],d=sqrt(x*x+y*y+z*z);double*q=D+4*(k*L+i);q[0]=d;q[1]=x/d;q[2]=y/d;q[3]=z/d;if(d<200)q[0]=1e9;if(p[1]<-7050)q[0]=1e9;}
 double B=0;int b1=0,b2=0,b3=0;
 for(int s=0;s<L+gm13;s+=step)for(int g=gmin12;g<=gmax12&&g<=s;g+=step)for(int h=0;h<240;h+=step){int G=g+h;if(G>s||h<1)continue;if(gm13&&!((g<=120&&(G>=121||h>=60&&0))||(g>120&&h>=60)))continue;
  int S[3]={s,s-g,s-G};double*q[3];int n=0;for(int k=0;k<3;k++){if(S[k]<L){double*z=D+4*(k*L+S[k]);if(z[0]<4000)q[n++]=z;}}
  if(n<2)continue;
  for(int i=1;i<n;i++)for(int j=i;j>0&&q[j][0]<q[j-1][0];j--){double*t=q[j];q[j]=q[j-1];q[j-1]=t;}
  if(q[0][0]>700)continue;double lim=main_(q[0][0],1);for(int i=1;i<n;i++)lim+=bon(q[i][0],1);if(lim<=B)continue;
  /* occlusion fraction by nearer ones; cone */
  double f[3]={1,1,1};int use[3]={1,1,1};double R=95,bestv=0;
  for(int m=1;m<(1<<n);m++){double ax=0,ay=0,az=0;int c_=0;for(int i=0;i<n;i++)if(m>>i&1){ax+=q[i][1];ay+=q[i][2];az+=q[i][3];c_++;}
    if(!(m&1))continue;double a=sqrt(ax*ax+ay*ay+az*az);ax/=a;ay/=a;az/=a;int ok=1;double h_=sqrt(ax*ax+az*az);
    double lo=1e9,hi=-1e9,lp=1e9,hp=-1e9;for(int i=0;i<n;i++)if(m>>i&1){double r=R/q[i][0];double yaw=(q[i][1]*az-q[i][3]*ax)/h_;double p=asin(q[i][2]);if(yaw-r<lo)lo=yaw-r;if(yaw+r>hi)hi=yaw+r;if(p-r*.85<lp)lp=p-r*.85;if(p+r*.85>hp)hp=p+r*.85;}
    if(hi-lo>.72||hp-lp>.55)continue;
    double v=0;for(int i=0;i<n;i++)if(m>>i&1){double F=1;for(int j=0;j<i;j++)if(1){double dt=q[i][1]*q[j][1]+q[i][2]*q[j][2]+q[i][3]*q[j][3];double an=acos(dt>1?1:dt);double ri=R/q[i][0],rj=R/q[j][0];double o=(ri+rj-an)/(2*ri);if(o<0)o=0;if(o>1)o=1;F-=o*.8;}if(F<0)F=0;v+=i?bon(q[i][0],F)*(F>0):main_(q[0][0],1);}
    if(v>bestv)bestv=v;}
  if(bestv>B){B=bestv;b1=S[0];b2=S[1];b3=S[2];}}
 out[4*e]=B;out[4*e+1]=b1;out[4*e+2]=b2;out[4*e+3]=b3;free(D);}}
