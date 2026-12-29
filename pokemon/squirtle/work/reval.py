# reval.py start OUT pools... : score old plans again, keep the best 14
from ev import *; import os,shutil
def one(f):
    I=pickle.load(open(f,'rb')); w=ldb(open(S,'rb').read()); w.nrand=0; w.step=0; b=(0,)
    for ag in (28.,28.5,29.,29.5,30.):
        z=fin(w,I[1],ag)
        if z is None: continue
        s=shot(z)[0]-300*z.nrand
        if s>b[0]: b=(s,I[1],ag)+tuple(I[3:])
    return b,f
S,O=sys.argv[1:3]
if __name__=='__main__':
    F=[f for p in sys.argv[3:] for f in glob.glob(p+'/*.p')]; 
    with mp.Pool(4) as P: R=P.map(one,F,1)
    seen={}; os.makedirs(O,exist_ok=True)
    for b,f in sorted(R,key=lambda q:-q[0][0]):
        if b[0]==0 or str(b[1]) in seen or len(seen)>=14: continue
        seen[str(b[1])]=1; pickle.dump(b,open(O+'/'+os.path.basename(f),'wb')); print(f,b[0],b[2])
