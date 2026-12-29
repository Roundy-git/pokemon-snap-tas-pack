from p1 import *
import random,time
def edit(b,y,p,dage,base=None):
    # find #2's slot = one whose T/yaw matches; spin 6deg per step while age<60
    b=reaim(b,y,p); return b
def slot2(b,k2):  # match anim .8*k mod 59
    t=[oracle.getpk(b,i)[0] for i in range(3)]; a=.8*k2%59; return min(range(3),key=lambda i:min(abs(t[i]-a),59-abs(t[i]-a)))
def order(b,m):
    s=[b[0x20+24*i:0x38+24*i] for i in range(3)]; s=[s[m]]+[s[i] for i in range(3) if i!=m]; return b[:0x20]+b''.join(s)+b[0x68:]
def search(b,k2,yaws,rounds=3,w=.03,n=60,seed=0,c0=None):
    """optimise aim+spin of #2 (main) in the game's scorer"""
    R=random.Random(seed); b=order(b,slot2(b,k2)); _,y,p=rec_view(b); nat=k2*math.pi/60; best=[(0,(*(c0 or (y,p)),yaws[len(yaws)//2]))]
    for r in range(rounds):
        J=[]
        for k in range(n*(2 if r==0 else 1)):
            c=best[k%min(4,len(best))][1]; a=R.choice(yaws) if r==0 else max(0,min(59,c[2]+R.choice((-2,-1,0,0,1,2)))); J.append((c[0]+w*R.gauss(0,1),c[1]+.7*w*R.gauss(0,1),a))
        O=oracle.prun([oracle.setpk(reaim(b,j[0],j[1]),0,yaw=(nat+j[2]*math.pi/30)%6.28318) for j in J],n=2); best=sorted(best+[(o['score'],j,o['clr'][:3],o['same']) for o,j in zip(O,J)],key=lambda a:-a[0])[:8]; w*=.45
    return best
if __name__=='__main__':
    import glob
    for f in sys.argv[1].split(','):
        N,J,r,O=pickle.load(open('shots/%s.p'%f,'rb')); t=time.time(); B=search(r['b'],r['k3']+int(sys.argv[2]),list(range(30,60)),rounds=4,n=100); print(f,J[4],r['k3'],[(b[0],tuple(round(x,4) for x in b[1]),*b[2:]) for b in B[:3]],round(time.time()-t),flush=True)
