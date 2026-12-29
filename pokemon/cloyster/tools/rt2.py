from p1 import *
import random,time
def order3(b,ks):
    t=[oracle.getpk(b,i)[0] for i in range(3)]; D=lambda i,k:min(abs(t[i]-.8*k%59),59-abs(t[i]-.8*k%59)); ix=[]
    for k in ks: ix.append(min((i for i in range(3) if i not in ix),key=lambda i:D(i,k)))
    s=[b[0x20+24*i:0x38+24*i] for i in range(3)]; m=[ix[1],ix[0],ix[2]]; return b[:0x20]+b''.join(s[i] for i in m)+b[0x68:]   # slots: #2,#1,#3
def mkp(b,ks,j):
    b=reaim(b,j[0],j[1])
    for sl,k,a in((0,ks[1],j[2]),(1,ks[0],j[3]),(2,ks[2],j[4])): b=oracle.setpk(b,sl,yaw=(k*math.pi/60+a*math.pi/30)%6.28318)
    return b
def search(b,ks,A2,A1,A3,rounds=4,w=.02,n=150,seed=0,c=None,nj=2):
    R=random.Random(seed); b=order3(b,ks); _,y,p=rec_view(b); best=[(0,c or (y,p,A2[0],A1[0],A3[0]))]; S=(A2,A1,A3)
    def mv(v,A): i=A.index(v)+R.choice((-2,-1,0,0,0,1,2)); return A[max(0,min(len(A)-1,i))]
    for r in range(rounds):
        J=[]
        for k in range(n):
            q=best[k%min(6,len(best))][1]; a=[R.choice(A) for A in S] if r==0 else [mv(v,A) for v,A in zip(q[2:],S)]; J.append((q[0]+w*R.gauss(0,1),q[1]+.7*w*R.gauss(0,1),*a))
        O=oracle.prun([mkp(b,ks,j) for j in J],n=nj); best=sorted(best+[(o['score'],j,o['clr'][:3],o['same']) for o,j in zip(O,J)],key=lambda a:-a[0])[:12]; w*=.5
    return best
fmt=lambda B,n=2:[(b[0],tuple(round(x,4) for x in b[1]),*b[2:]) for b in B[:n]]
if __name__=='__main__':
    f=sys.argv[1]; k12,k23=160,116; N,J,r,O=pickle.load(open('shots/%s.p'%f,'rb')); k=r['k3']-2; ks=(k+k23+k12,k+k23,k); A=list(range(60))
    for nm,a2,a1,a3 in eval(sys.argv[2]): print(f,k,nm,fmt(search(r['b'],ks,a2,a1,a3)),flush=True)
