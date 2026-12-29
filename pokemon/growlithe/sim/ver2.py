from dyn2 import *
from score import prun
import struct
def rec(D,M): return record(2,5,D['eye'],at_of(D['eye'],D['yaw'],D['pitch']),[G(a,t,(x,h,z),y) for a,t,x,h,z,y in M])
if __name__=='__main__':
    R=pickle.load(open('dyn2.p','rb'))[:8]+[r for r in pickle.load(open('dyn2.p','rb')) if r[0]=='A'][:1]; P=prun([rec(*r[2]) for r in R])
    for (k,f,(D,M)),p in zip(R,P):
        ev=D['ev']; b=ev[-1]; la=ev[-2]
        print(k,round(f),'GAME',p['score'],'same',p['same'],'clr',p['clr'][:3],'tot',p['tot'][:3],'| road %.3f lat %.2f'%(E[D['i'],3],E[D['i'],4]),'| throw->photo',D['T']-D['thr'][0],'burst->photo',D['T']-b[0],'pitch %.2f'%D['thr'][2],'T',D['T'],'apples',[(int(e[0]),round(e[2]),round(e[3])) for e in ev[:-1]],'ball',np.round(b[2:]),[(NAME[q[0]],q[1]) for q in M],'last apple still there' if D['T']-la[0]<340 else 'last apple gone')
