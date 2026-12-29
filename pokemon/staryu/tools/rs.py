import sys; sys.path[:0]=['/tmp/w/emu','/srv/st']
from oracle import *
from re1 import view
import math,glob,numpy as np,time
BASE=pickle.load(open('/srv/st/X_f3.p','rb'))['photo']; O=(-14000,6000,-12000)
def rec(E,st,yw,pt):
    p=setf(BASE,8,*[E[i]+O[i] for i in range(3)])
    for i,s in ((3,st[0]),(0,st[1]),(1,st[2])): p=setpk(p,i,s[0]+O[0],s[1]+O[1],s[2]+O[2],s[3],s[5])
    return view(p,yw,pt)
def score(L): return prun(L)
if __name__=='__main__':
    P=[]
    for f in glob.glob('K_*.p'):
        for x in pickle.load(open(f,'rb'))[:25]: P.append((f,x))
    x=pickle.load(open('X_f3.p','rb')); print(struct.unpack('>6f',BASE[8:32]))
    V=[(0,0)]+[(a,b) for a in (-.07,-.035,0,.035,.07) for b in (-.05,-.025,0,.025,.05)]
    L=[(i,v) for i in range(len(P)) for v in V]; t=time.time(); r=score([rec(P[i][1][13],P[i][1][14],P[i][1][8]+v[0],P[i][1][9]+v[1]) for i,v in L]); print(len(L),round(time.time()-t))
    B={}
    for (i,v),q in zip(L,r):
        if i not in B or q['score']>B[i][0]: B[i]=(q['score'],v,q['clr'][:4],q['same'])
    for i in sorted(B,key=lambda i:-B[i][0])[:12]: x=P[i][1]; print(P[i][0],B[i],'sim %.0f'%x[0],x[4],x[5],x[15],x[12])
    pickle.dump([(B[i],P[i]) for i in sorted(B,key=lambda i:-B[i][0])],open('RS.p','wb'))
