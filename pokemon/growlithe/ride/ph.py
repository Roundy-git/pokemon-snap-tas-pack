# ph.py tag k : aim plan k from state tag, photo in the game at a few moments, game's own score
from feed import *; from aim import seq,runa,ev
from score import prun
tag=sys.argv[1]; back,R=pickle.load(open('aim_%s.p'%tag,'rb')); w=wb(open('st/w_%s.wb'%tag,'rb').read()); w.nrand=0; g=G('ph'+tag,115); t0=time.time(); PH=[]
for k in sorted(range(len(R)),key=lambda k:-R[k][0][0])[:int(sys.argv[2])]:
    if time.time()-t0>75: break
    B,b0=R[k]; T=back; S=seq(B[1],T); g.load(tag); TOL[0]=2e-4; ZE,i,note=feed(g,w,S[:-2],tag+'p',14)
    if i<len(S)-2: TOL[0]=6e-3; g.load(tag); ZE,i,note=feed(g,w,S[:-2],tag+'p',14); print('loose',k,i)
    if i<len(S)-2: print('stuck',k,i); continue
    g.save(tag+'_y'); ni=len(g.inp)
    for wt in range(4):
        g.load(tag+'_y'); del g.inp[ni:]
        for _ in range(wt): g.step('Z')
        g.step('A Z')
        for _ in range(8): g.step('Z')
        PH.append((bytes(g.e.rd(0x800B0598,0x3a0)),list(g.inp),k,wt))
g.e.close(); pickle.dump(PH,open('PH_%s.p'%tag,'wb')); Q=prun([p[0] for p in PH],n=1)
for p,q in zip(PH,Q): print(p[2],p[3],q['score'],q.get('same'),q['clr'][:4],q['tot'][:4])
