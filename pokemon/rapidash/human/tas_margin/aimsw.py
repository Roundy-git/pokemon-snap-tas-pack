# aimsw.py state tag "[kA,..]" "[yaw,..]" pit [ks]: real photos from a saved moment; which Rapidash is main and what it scores
from ph import *
st,tag=sys.argv[1:3]; KA=eval(sys.argv[3]); Y=eval(sys.argv[4]); pit=float(sys.argv[5]); d=D('as'+tag,st,secs=112); R=[]; T=time.time()
def lab(b):
    E=np.array(struct.unpack('>6f',b[8:32])); ya=math.atan2(E[3]-E[0],E[5]-E[2]); L=[struct.unpack('>I5f',b[0x20+24*k:0x38+24*k]) for k in range(6)]; L=[l for l in L if l[0]>>19==78]
    be=[math.atan2(l[2]-E[0],l[4]-E[2]) for l in L]; o=sorted(range(len(L)),key=lambda k:-be[k]); N=['?']*len(L)
    for j,k in enumerate(o): N[k]='LMR'[j] if len(L)==3 else str(j)
    return ya,math.asin((E[4]-E[1])/20),N
if __name__=='__main__':
    for kA in KA:
        for y in Y:
            if time.time()-T>60: break
            d.load(st); d.sx=d.sy=0
            while d.k<298: d.steer(y,pit,'',mx=75,sl=12,gain=420)
            while d.k<kA: d.step('Z',0,0)
            d.step('Z A',0,0); d.step('Z A',0,0)
            for i in range(6): d.step('Z',0,0)
            R.append((kA,y,bytes(d.e.rd(0x800B0598,0x3a0))))
    d.e.close(); O=prun([r[2] for r in R],n=1); pickle.dump((R,O),open('as_%s.p'%tag,'wb'))
    print('keys',sorted(O[0].keys()))
    for (kA,y,b),o in zip(R,O):
        ya,pi,N=lab(b); print(kA,'yaw %.3f pit %.3f'%(ya,pi),o['score'],'bonus',o['same'],'main pts',(o['score']-o['same'])//2,'first',N,'clear',o['clr'][:3],'tot',o['tot'][:3],'pic',o['pic'][:3])
