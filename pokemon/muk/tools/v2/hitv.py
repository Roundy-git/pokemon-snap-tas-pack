from aim import *; from sh4 import info4
I,rec=pickle.load(open('FU.p','rb')); y0,p0=info4(rec)[1:3]
A=[(y0+a,p0+b) for a,b in ((0,0),(-.012,0),(.012,0),(0,.004),(0,-.004),(-.025,0.002),(.02,.003))]
def an(r,i,a,t): return setpk(r[:0x20+24*i]+struct.pack('>I',(89<<19)|(a<<13))+r[0x24+24*i:],i,t=t)
J=[];K=[]
for nm,i in (('G1',1),('G2',2)):
    for a in range(5):
        for t in range(0,30,3):
            for j,(y,q) in enumerate(A): J.append(reaim(an(rec,i,a,float(t)),y,q)); K.append((nm,a,t,j))
T0=time.time(); R=prun(J,n=3); print(len(J),'%.0fs'%(time.time()-T0)); B={}
for k,z in zip(K,R):
    c=[(c,u) for c,u in zip(z['clr'],z['tot']) if u>0]; B.setdefault(k[:2],{}).setdefault(k[2],[]).append((z['score'],c))
pickle.dump((K,R),open('hitv.p','wb'))
for k in B:
    print(k,{t:max(v)[0] for t,v in B[k].items()},'best',max(max(v) for v in B[k].values()))
