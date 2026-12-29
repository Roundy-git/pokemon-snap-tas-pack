# fin3.py tag : after live.py/take3.py: aim, photo at several moments, real score
from take2 import *
import subprocess
tag=sys.argv[1]; secs=sys.argv[2] if len(sys.argv)>2 else '30'; wb='/tmp/%s.wb'%tag; W=W3(); q_=open(wb,'rb').read(); C.memmove(C.byref(W),q_,C.sizeof(W)); g=G('f'+tag,1200); g.load(tag+'_x'); pre=len(g.inp); LV=pickle.load(open('live_%s.p'%tag,'rb')); st_=LV['st']; acts=LV['done']; o=(0,acts,LV['bt']); L=None
P=[subprocess.Popen(['python3','f3/aimz.py',wb,'/tmp/%s_a.p'%tag,'0',str(s),secs,'/tmp/%s_%d.p'%(tag,s)],stdout=subprocess.DEVNULL) for s in (1,2,3,4)]; [p.wait() for p in P]
D=max((pickle.load(open('/tmp/%s_%d.p'%(tag,s),'rb')) for s in (1,2,3,4)),key=lambda d:d['v']); print('aim plan',D['v'],D['p'],len(D['S']))
print('checked worst/aims',__import__('aimz').rob(__import__('aimz').runz(W,D['S'])[0],True)); 
PH=[]; ok=0
for sh in ([0] if os.environ.get('TF') else range(7)):
    S=D['S'][:1]+[(0,0,0)]*sh+D['S'][1:]; g.load(tag+'_x'); ZE,i,note=feed(g,W,S[:-4],tag+'p')
    if i<len(S)-4: print('shift',sh,'stuck at',i); continue
    zz,_=__import__('aimz').runz(W,S); print('shift',sh,'sim',round(__import__('aimz').sc(zz,True).total),dev(g,ZE[i])); g.save(tag+'_y'); ni=len(g.inp); ok+=1
    for wt in range(5):
        g.load(tag+'_y'); del g.inp[ni:]
        for u in S[-4:-1][:max(0,min(3,wt+1))]+[(0x2000,0,0)]*max(0,wt-2): g.step('Z',u[1],u[2])
        g.step('A Z')
        for _ in range(8): g.step('Z')
        PH.append((bytes(g.e.rd(0x800B0598,0x3a0)),list(g.inp)))
    if ok>=3: break
pickle.dump(PH,open('PHALL_%s.p'%tag,'wb')); g.e.close(); R=prun([p[0] for p in PH],n=1); print([(r['score'],r['same']) for r in R]); m=max(range(len(R)),key=lambda k:R[k]['score']); r=R[m]
print(tag,'plan',o[0],'aim',D['v'],'GAME',r['score'],'same',r['same'],r['clr'][:4],r['tot'][:4]); pickle.dump(dict(b=PH[m][0],inp=PH[m][1],sc=r,st=st_,plan=D,acts=acts,L=L,pre=pre),open('ph_%s_%d.p'%(tag,r['score']),'wb'))
