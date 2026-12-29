# game scorer on refined layouts (fine aims), plus how much each error costs
from syn import *; import sys
def G(cs,**k): return score([((IL,K-TL),(TM-4,K-TM),(TR-4,K-TR),eye(p,la)) for TM,TR,TL,IL,K,p,la,*_ in cs],**k)
if __name__=='__main__':
    C=[]
    for f in sys.argv[1:]:
        for v,c in pickle.load(open('rf_%s.p'%f,'rb'))[:4]: C.append((f,v,c))
    g=G([c for _,_,c in C],pits=(-.06,-.03,0.),ny=6,dy=.012)
    for (f,v,c),x in zip(C,g): print(f,'sim',round(v),'game',x,c[:5],'p %.4f la %.2f'%(c[5],c[6]))
