import t6
def tmx(k): n=k+1; c=(n-1)//101; return round(min(.8*(n-101*c),80.),3)
t6.tm=tmx
import t13,t14
t14.tm=tmx
from t14 import *
import sys
if __name__=='__main__':
    lo,hi=int(sys.argv[1]),int(sys.argv[2]); s0=float(sys.argv[3])
    for d in range(0,1): pass
    Z=pickle.load(open('t14.p','rb')); C_=[(c,(0,(0,0,b[1]),b[2],b[3],b[4])) for b,c in Z]
    # extra plans from the wide list
    seen={c[:3] for c,_ in C_}; ex=[c for c in cands(230) if c[:3] not in seen][:140]
    t=time.time(); J=[(c,x,5,s0) for c,x in C_]+[(c,(0,(0,0,c[5]),EM,(1.39,.9),[0,0,1]),5,s0*.4) for c in ex]
    J=J[lo:hi]; out=[]
    with mp.get_context('fork').Pool(4) as p:
        for z in p.imap_unordered(pol,J,1):
            out.append(z)
            if time.time()-t>95: break
        p.terminate()
    out.sort(key=lambda z:-z[0][0]); pickle.dump(out,open('t28_%d.p'%lo,'wb')); print(len(out),'of',len(J))
    for b,c in out[:9]: print(b[0],'k',b[1],b[2].round(),np.round(b[3],3),b[4],c[:4])
