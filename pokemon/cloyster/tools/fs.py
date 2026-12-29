from p1 import *
import random
def fsearch(b,n=200,w=.012,rounds=2,seed=0,nj=2,c=None):
    R=random.Random(seed); _,y,p=rec_view(b); c=c or (y,p); al=[]
    for r in range(rounds):
        J=[(c[0]+w*R.gauss(0,1),c[1]+w*R.gauss(0,1)) for _ in range(n)]; O=oracle.prun([reaim(b,*j) for j in J],n=nj); al+=[(o['score'],round(j[0],4),round(j[1],4),o['clr'][:3],o['same']) for o,j in zip(O,J)]
        # robust: mean score of neighbours within .0025
        t=max(al)[0]; c=max(al)[1:3]; w*=.4
    al.sort(reverse=True); return al
if __name__=='__main__':
    for f in sys.argv[1].split(','):
        N,J,r,O=pickle.load(open('shots/%s.p'%f,'rb')); print(f,J[0],J[4],'k3',r['k3'],'hit',r['hit'],fsearch(r['b'])[:3],flush=True)
