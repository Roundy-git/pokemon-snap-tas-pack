import re
s=open('take2.py').read()
s=s.replace("def feed(","""def ioff(g,ZE,k,j):
    # offset in steps of the item thrown at step j, game against simulator; None = not there
    of=OFFW[g.z.blk]; I=[(t['p'][0]-of[0],t['p'][1],t['p'][2]-of[1]) for t in g.items() if t['st']==1]
    new=max(ZE[j+1].id[x] for x in range(8))
    for dk in (0,-1,1,-2,2):
        z=ZE[min(k+dk,len(ZE)-1)]
        for x in range(8):
            if z.id[x]==new and z.it[x].state>0 and any(sum(abs(p[c]-z.it[x].pos[c]) for c in range(3))<2 for p in I): return dk
    return None
def feed(""",1)
s=s.replace("if ok: i=i2; fr+=1; pn=n; continue","""if ok and n==1:
                for j in (i2-4,i2-5,i2-6,i2-7,i2-8):
                    if 0<=j<N and L[j][0]&0xC000 and not L[j][0]&0x2000: OF.setdefault(j,{})[i2]=ioff(g,ZE,i2,j)
                j=i2-8
                if 0<=j<N and j in OF:
                    q=[OF[j][a] for a in OF[j] if i2-4<=a<=i2]
                    if q.count(0)*2<len(q):
                        note.append((j,'throw',q)); ok=False
                        while len(sn)>1 and sn[-1][1]>j+1: sn.pop()
            if ok: i=i2; fr+=1; pn=n; continue""").replace("pn=0\n","pn=0; OF={}\n",1)
open('take2.py','w').write(s)
