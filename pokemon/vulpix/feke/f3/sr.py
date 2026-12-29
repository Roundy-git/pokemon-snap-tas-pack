# sr.py world seed secs per n0 [T0] : many searches, real picture score of each result
from ev import *
def judge(w,r,ds=(-4,0,4)):
    B=(0,)
    for d in ds:
        if r[2]+d<14: continue
        z=replay(w,r[1],r[2]+d)
        if z.nrand: continue
        b=shot(z)
        if b[0]>B[0]: B=(b[0],r[2]+d,b,desc(z))
    return B
if __name__=='__main__':
    wf=sys.argv[1]; seed=int(sys.argv[2]); secs=float(sys.argv[3]); per=float(sys.argv[4]); n=int(sys.argv[5]); T0=float(sys.argv[6]) if len(sys.argv)>6 else 250; w=ldw(wf); w.nrand=0; O=[]; t0=time.time(); k=0
    while time.time()-t0<secs-per:
        k+=1; r=anneal(w,n+k%3,None,per,seed*1000+k,T0); B=judge(w,r)
        O.append((B[0],r[1],B[1],r[0])); B[0]>5450 and print(seed,'guess',round(r[0]),'REAL',B[0],'n',len(r[1]),'bt',B[1],sd(B[2][3]),'|',B[3][B[3].index('main'):],flush=True)
    O.sort(key=lambda r:-r[0]); pickle.dump(O,open('sr_%s_%d.p'%(wf[2:-2],seed),'wb'))
