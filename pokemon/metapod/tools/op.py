# where can each hanging Metapod be hit from? dash to m0, slow, try turns
from plan import *
t0=time.time(); S0=Sim(); print(S0.z.blk,S0.z.m,S0.z.eye[:]); w=int(sys.argv[1])
S=S0.copy(); out=[]; nxt=.1
while S.z.m<.8 and S.z.blk==3:
    S.step(0x10)
    if S.z.m>=nxt:
        nxt+=.02
        if int(round(nxt/.02))%4!=w: continue
        for k in range(4):
            for seq in ((),(CR,),(CL,),(CR,CR),(CU,)):
                v,Q,x=aimthrow(S,k,seq,48,0 if S.z.m>.42 else 0x10,tries=90)
                if v<66: print('m%.3f M%d'%(S.z.m,k+1),seq,'miss %.0f'%v,x,'throw at m%.3f cp%.2f'%(Q.z.m,Q.z.cp),flush=True)
    if time.time()-t0>100: break
print('t',time.time()-t0)
