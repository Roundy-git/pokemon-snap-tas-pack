# fa.py tags: fine re-aim of recorded real photos: best score, its breakdown, share of aims >=5680 (cursor unlocked / natural)
from shr4 import *
import sys
def fine(b,N,n=4,locked=False):
    mb,dm=mbear(b,N); y0=mb+math.asin(min(1,52/dm)); b2=lfirst(clr(b),N); A=[(y0+dy,p) for dy in np.arange(-.03,.07,.01) for p in np.arange(-.06,.021,.02)]
    return A,prun([reaim(b2,y,p) for y,p in A],n=n),y0
if __name__=='__main__':
    for t in sys.argv[1].split(','):
        for v,ks,ev,s,R in pickle.load(open('shm_%s.p'%t,'rb')):
            o_=''
            for k,_,b in R:
                if len(sys.argv)>2 and k not in eval(sys.argv[2]): continue
                ya,pi,N=lab(b)
                if len(N)!=3: continue
                A,o,y0=fine(b,N); i=max(range(len(o)),key=lambda i:o[i]['score']); q={a:(c if not isinstance(c,(list,tuple)) else c[:3]) for a,c in o[i].items() if a!='score' and not isinstance(c,(dict,bytes))}
                print(t,list(v)[0],'p%.4f'%s['p'],k,'best',o[i]['score'],'at %.3f %.2f'%(A[i][0]-y0,A[i][1]),N,str(q)[:420],'n>=5680:',sum(x['score']>=5680 for x in o),flush=True)
