#define _GNU_SOURCE
#include <signal.h>
#include <sys/time.h>
#include <ucontext.h>
#include <stdio.h>
#include "an.c"
static unsigned long PC[200000]; static int NP=0;
static void h(int s,siginfo_t*i,void*u){ if(NP<200000)PC[NP++]=((ucontext_t*)u)->uc_mcontext.gregs[REG_RIP]; }
void tp_(const Course*C,const W3*w0,const Act*a,int n){ struct sigaction sa={0}; sa.sa_sigaction=h; sa.sa_flags=SA_SIGINFO|SA_RESTART; sigaction(SIGPROF,&sa,0); struct itimerval t={{0,1000},{0,1000}}; setitimer(ITIMER_PROF,&t,0); for(int r=0;r<2500;r++){ W3 w=*w0; for(int i=0;i<n;i++)doact(C,&w,&a[i]); int bt; W3 bw; tail(C,&w,&bt,&bw);} struct itimerval z={{0,0},{0,0}}; setitimer(ITIMER_PROF,&z,0); FILE*f=fopen("/tmp/pc.txt","w"); unsigned long base=0; FILE*m=fopen("/proc/self/maps","r"); char l[500]; while(fgets(l,500,m))if(strstr(l,"libtp.so")){sscanf(l,"%lx",&base);break;} for(int i=0;i<NP;i++)fprintf(f,"0x%lx\n",PC[i]-base); fclose(f); }
