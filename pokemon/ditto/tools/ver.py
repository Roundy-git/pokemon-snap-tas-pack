import sys,pickle; sys.path[:0]=['/srv/sim/s','/srv/sim','/srv/bz/score']
sys.argv=['x']
import an
from an import *; from score import prun
def mons(s,dt=(0,0,0)): return [dict(id=132,anim=a,time=float(t)+d,pose=14 if a==7 else 0,pos=(float(x),1000.,float(z)),yaw=float(y)%6.2831) for (a,t),(x,z),y,d in zip(s['a'],[s['p0'],s['p1'],s['p2']],s['y'],dt)]
def cam(s): e=E[s['e']]; eye=(float(e[0]),float(e[1]+s['b']-1),float(e[2])); return eye,at_of(eye,s['w'],s['t'])
if __name__=='__main__':
    o=pickle.load(open('pc_T.p','rb'))[:10]
    for f in('B1','A3','C1','A2'): o+=pickle.load(open(f'an_{f}.p','rb'))[:1] if f!='A2' else []
    import os
    R=[]
    for v,s in o: eye,at=cam(s); R.append(record(4,1,eye,at,mons(s)))
    for (v,s),r in zip(o,prun(R)): print(round(v)-27,r['score'],r['same'],r['clr'][:3],r['tot'][:3],s['a'],round(float(E[s['e']][3]),3))
    pickle.dump(R,open('verR.p','wb'))
