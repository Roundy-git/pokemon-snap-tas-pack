from n1 import *
import random
tag=sys.argv[1]; base=sys.argv[2]; kw=eval(sys.argv[3]); T=float(sys.argv[4]); g=H('w'+tag); t0=time.time(); rnd=random.Random(int(tag)); B=dict(pre=12,dT=1,wait=46,mn=(0,-100,24),dM=1); R=[]
XR=eval(sys.argv[5]) if len(sys.argv)>5 else (-80,40,-40,50)
while time.time()-t0<T:
    la=(rnd.randrange(XR[0],XR[1]+1,5),rnd.randrange(XR[2],XR[3]+1,5),rnd.choice([5,6,7]))
    L,s=mkn(last=la,**B,**kw); o,p=go2(g,L,4826,base,4641,trace=False); m=show(o,'main'); b=show(o,'back')
    es=[a[0] for a in m if a[1]=='eat']; R.append((la,es[:1],m[-1][1:5],b[-1][1])); pickle.dump(R,open('n12_%s.p'%tag,'wb'))
g.e.close()
for r in sorted(R,key=lambda r:abs(r[2][2]+415)+abs(r[2][3]-950)+100*min(abs(r[2][1]-6.3),abs(r[2][1]+6.2832-6.3)) if r[2][0]=='eat' else 9999)[:9]: print(base,*r)
