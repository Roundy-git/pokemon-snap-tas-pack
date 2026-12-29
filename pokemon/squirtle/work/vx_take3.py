# take3.py STATE result.p tag [secs] : play a plan's throws in the game (a press the game reads a step late is planned a step late), aim again from the real state, take the photo, score it with the game's scorer
from take2 import *
import subprocess
st_,f,tag=sys.argv[1:4]; secs=sys.argv[4] if len(sys.argv)>4 else '25'; o=pickle.load(open(f,'rb')); acts,bt=o[1],o[2]; w=ldw('w_%s.p'%st_); w.nrand=0
L,_=lst(w,acts,[(0,0,0)]*9); g=G('t'+tag,900); 
SH=set()
for tr in range(8):
    g.load(st_); ZE,i,note=feed(g,w,L,tag); 
    if i>=len(L): break
    T_=[x for x in note if len(x)==3 and x[1]=='throw']
    print('try',tr,'stopped at',i,'of',len(L),T_[-1:],flush=True)
    if not T_:
        fi=max(x[0] for x in note if x[0]=='back' or x[0]!='back' and len(x)==3 for x in [(x[1],) if x[0]=='back' else (x[0],)]); j=fi+1
        while j>0 and L[min(j,len(L)-1)]==L[min(j,len(L)-1)-1] or j>=len(L): j-=1
        if (j,'s') in SH: j=[x for x in range(j-1,0,-1) if L[x]!=L[x-1] and (x,'s') not in SH][0]
        SH.add((j,'s')); print('late change at',j,L[j-1:j+2]); L[j]=L[j-1]
        if L[j][0]&0xC000: L[j]=(L[j][0]&~0xC000,)+L[j][1:]
        continue
    j=min(x[0] for x in T_); q=[x[2] for x in T_ if x[0]==j][0]; q=sorted(9 if a is None else a for a in q)[len(q)//2]; d=-1 if q in(1,2) else 1; k=L[j][0]&0xC000; L[j]=(L[j][0]&~0xC000,)+L[j][1:]; L[j+d]=(L[j+d][0]|k,)+L[j+d][1:]
else: sys.exit('too many tries')
W=ZE[len(L)]; print('rode',len(L),'steps',dev(g,W),'blk',W.c.blk)
g.save(tag+'_x'); wb='/tmp/%s.wb'%tag; open(wb,'wb').write(bytes(W)); pre=len(g.inp); inp0=list(g.inp); pickle.dump((0,[],max(14,bt-9),0),open('/tmp/%s_a.p'%tag,'wb'))
z=cpw(W); run(z,[(0,max(6,bt-9),0,0)]); b=shot(z); print('after the real throws the photo would be',b[0],flush=True)
P=[subprocess.Popen(['python3','aimz.py',wb,'/tmp/%s_a.p'%tag,'0',str(s),secs,'/tmp/%s_%d.p'%(tag,s)],stdout=subprocess.DEVNULL) for s in (1,2,3)]; [p.wait() for p in P]
D=max((pickle.load(open('/tmp/%s_%d.p'%(tag,s),'rb')) for s in (1,2,3)),key=lambda d:d['v']); print('aim plan',D['v'],D['p'],len(D['S']))
print('checked worst/aims',__import__('aimz').rob(__import__('aimz').runz(W,D['S'])[0],True)); 
PH=[]; ok=0
for sh in range(7):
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
g.e.close(); R=prun([p[0] for p in PH],n=1); print([(r['score'],r['same']) for r in R]); m=max(range(len(R)),key=lambda k:R[k]['score']); r=R[m]
print(tag,'plan',o[0],'aim',D['v'],'GAME',r['score'],'same',r['same'],r['clr'][:4],r['tot'][:4]); pickle.dump(dict(b=PH[m][0],inp=PH[m][1],sc=r,st=st_,plan=D,acts=acts,L=L,pre=pre),open('ph_%s.p'%tag,'wb'))
