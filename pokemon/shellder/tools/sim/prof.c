#include "sim.c"
#include <stdio.h>
void prof(const double*v,double cu){double E[3],D[24],q,l;int st[6],id[6],kk[4],o[30],mi,n=0;clock_t t=clock();for(int i=0;i<2000;i++)n=geo(v,E,D,st,id,&q,&l,kk);printf("geo us %.1f\n",(double)(clock()-t)/2000);
 t=clock();for(int i=0;i<1000;i++)eval2(E,v[6],v[7],n,st,D,o,0);printf("eval2 us %.1f\n",(double)(clock()-t)/1000);
 t=clock();for(int i=0;i<1000;i++)eval2(E,v[6],v[7],0,st,D,o,0);printf("terrain us %.1f\n",(double)(clock()-t)/1000);
 static float z[W*H];t=clock();for(int i=0;i<100000;i++){for(int k=0;k<W*H;k++)z[k]=9+i;}printf("clr us %.2f %f\n",(double)(clock()-t)/100000,z[5]);fflush(stdout);}
