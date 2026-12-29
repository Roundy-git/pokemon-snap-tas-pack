# fins.py STATE aims.p TAG : real aim, photo at several moments, real score
from ride import *
import sys; sys.path[:0]=['/srv/bz/score']
from aims import runs,sc
try: prun
except NameError: from score import prun
b,af,tag=sys.argv[1:4]; w=ldb(open('st/%s.wb'%b,'rb').read()); w.nrand=0; D=pickle.load(open(af,'rb')); S=D['S']; H=runs(w,S); print('sim',[sc(h).total for h in H[-4:]],len(S))
g=G('F'+tag,300); g.load(b); pre=len(g.inp); PH=[]
cut=len(S)-6; ZE,i,note=feed(g,w,S[:cut],'F'+tag,60); print('fed',i,cut,note[-4:]); print(dv(g,ZE[i])); g.save(tag+'_y'); ni=len(g.inp)
for wt in range(-3,6):
    g.load(tag+'_y'); del g.inp[ni:]
    T=(S[cut:]+[(0x2000,0,0)]*9)[:max(0,6+wt)]
    for u in T: g.step('Z',u[1],u[2])
    a=g.mons((27,))[0]['at']; g.step('A Z')
    for _ in range(10): g.step('Z')
    PH.append((bytes(g.e.rd(0x800B0598,0x3a0)),list(g.inp),wt,a))
g.e.close(); pickle.dump(PH,open('PH_%s.p'%tag,'wb')); R=prun([p[0] for p in PH],n=1)
for p,r in zip(PH,R): print(p[2],round(p[3],1),r['score'],r['same'],r['clr'][:4],r['tot'][:4],{k:v for k,v in r.items() if k not in('clr','tot','score','same')} if p[2]==0 else '')
m=max(range(len(R)),key=lambda k:R[k]['score']); r=R[m]; print('GAME',r['score']); pickle.dump(dict(b=PH[m][0],inp=PH[m][1],sc=r,pre=pre),open('ph_%s_%d.p'%(tag,r['score']),'wb'))
