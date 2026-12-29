from ph import *; import pickle,numpy as np
L,ev=pickle.load(open('/tmp/w/rt/r2.p','rb')); PATH=[(r['mt'],r['cam'][:3]) for r in L if r['mt'] and 5.4<r['mt']<6.7]
def eye(m): return min(PATH,key=lambda q:abs(q[0]-m))
if __name__=='__main__':
    J=[];K=[]
    for m0 in np.arange(5.5,6.5,.1):
        m,E=eye(m0); b=int(m)
        P=LP[b][0]; 
        for t in range(2,265,8):
            y=math.atan2(P[2]-E[0],P[4]-E[2]); d=math.hypot(P[2]-E[0],P[4]-E[2])
            J.append(mk(b,E,aim(E,y,-.02),[(0,float(t))])); K.append((round(m,3),t))
    R=prun(J); Z={k:(r['score'],r['clr'][0],r['px'][0],r['tot'][0],r['pic'][0]) for k,r in zip(K,R)}
    pickle.dump(Z,open('/srv/lp/sc1.p','wb')); ms=sorted({k[0] for k in Z}); ts=sorted({k[1] for k in Z})
    print('t   ',ms)
    for t in ts: print(t,[ '%d/%d/%d'%(Z[m,t][0],Z[m,t][1],Z[m,t][3]) for m in ms])
