import pickle,glob
from fs import *
def cyc(log):
    """emergences: (T,anim,yawdeg) and seed-at-T function"""
    S={T:s for T,s,_,_ in log}; Em=[]
    for (a,b) in zip(log,log[1:]):
        if a[3]&3 and not b[3]&3:
            r,_=rolls(a[1],2); # seed before
            Em.append((b[0],b[2],a[1],b[1]))
    return S,Em
if __name__=='__main__':
    D=[x for f in glob.glob('j1_*.p') for x in pickle.load(open(f,'rb'))]; print(len(D)); seen=set(); hits=[]
    for pl,log in D:
        S,Em=cyc(log); key=log[-1][1]; seen.add(key)
        # landing at even T: use seed at T
        for T in range(3074,3190,2):
            if T not in S: continue
            r,_=rolls(S[T],3)
            if 10<=r[0]*100>>16<20 and r[1]*100>>16<20: hits.append((T,r[2]*360>>16,[(q[0]-T,q[1]) for q in Em if q[0]>3000],pl))
    print(len(seen)); 
    for h in hits[:40]: print(h)
