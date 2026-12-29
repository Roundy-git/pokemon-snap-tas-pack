from al import *
P=lambda f:pickle.load(open(f,'rb'))
b=P('best5930.p'); ee,src=P('E_44_69_1351_1_30_0_29_4_0.p'); print(src)
A=[tuple(P('s2_42_16_-30.p')), [('',)]*150, P('L2_24_11_60_25.p'), P(src+'.p'), ee, b[2]]
J=[tuple(a)+(0,0) if len(a)==1 else tuple(a) for L in A for a in L]; print([len(a) for a in A],len(J))
pickle.dump(J,open('J.p','wb'))
if __name__=='__main__':
    e=open_('j1',secs=200); e.load(W+'k1340.State'); t0=time.time()
    for a in J: e.step(*a)
    q=e.rd(0x800B0598,0x3a0); print('same photo',q==b[3],T(e),round(time.time()-t0)); e.save(W+'shot5930.State'); print(oracle.prun([q],n=1)[0]['score']); e.close()
