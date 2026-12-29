#include "rast_bf.c"
#include <stdio.h>
#include <stdint.h>
// score with mon 'any' as main candidate; o: 5 per mon
static double face(double yaw,double cy){double d=remainder(yaw-(cy+M_PI),2*M_PI);return fabs(d)*180/M_PI;}
static const int PT[12]={1000,750,800,750,750,800,1000,350,200,100,50,10};
double score(const double*E,double yaw,double pit,int n,const int*st,const double*D,int*o,int*mi){
  eval2(E,yaw,pit,n,st,D,o,0); double f[4],p[4],best=0;int m=-1,mc=0;
  for(int i=0;i<n;i++){int*q=o+5*i;double tot=q[1]?(double)q[0]*q[2]/q[1]:q[0]*4.;int cl=q[3];f[i]=cl>=4?200+800.*((cl>768?768:cl)-4)/764:0;p[i]=tot>0?fmin(1,cl/tot):0;if(q[4]>mc){mc=q[4];m=i;}}
  *mi=m; if(m<0){double s=0;for(int i=0;i<n;i++)s+=f[i]*p[i]*.3;return s;}
  int b=(int)(face(D[4*m+3],yaw)/15);double s=f[m]*p[m];if(p[m]<.6)return s;s=2*(s+PT[b>11?11:b]);
  for(int i=0;i<n;i++)if(i!=m)s+=f[i]*p[i];return s;}
