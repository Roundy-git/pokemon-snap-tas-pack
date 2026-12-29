from rl import *
e=Biz('b2',secs=60); e.step(); e.load('/srv/bz/w/r286.State')
for n in range(6): e.step('A' if n<2 else '')
print(off(e),e.w(0x80040CF4)); e.save('/srv/bz/w/S0.State'); 
for ta,sx,sy in ((4,0,0),(5,0,0),(4,0,40),(4,-60,40)):
    e.load('/srv/bz/w/S0.State'); L=[]
    for n in range(200):
        e.step('A' if n in(ta,ta+1) else '',sx if n<=ta else 0,sy if n<=ta else 0); L.append((e.w(0x80040CF4),cart(e),items(e),pokes(e) if n%10==0 or n>50 else None))
    k=next((i for i,l in enumerate(L) if l[2]),None); print('press',ta,sx,sy,'item idx',k)
    if k is None: continue
    i=L[k][2][0]; c=L[k][1]; S=simthrow(i['p'],i['v']); print(' T',L[k][0],'eye',[round(v) for v in c['eye']],'at',[round(a-b,2) for a,b in zip(c['at'],c['eye'])],'item',[round(v,1) for v in i['p']],[round(v,2) for v in i['v']])
    err=[max(abs(a-b) for a,b in zip(L[k+j+1][2][0]['p'],S[j][:3])) for j in range(min(len(S),len(L)-k-1)) if L[k+j+1][2]]
    print(' err by step',[round(x,1) for x in err[::12]],'contacts sim',[(j+1,*S[j][:3].round()) for j in range(len(S)) if S[j][3]][:5])
    ch=[(L[j][0],[(round(p['x']),round(p['z'])) for p in L[j][3] if p['beh'] and hex(p['anim'])[-4:]=='3810']) for j in range(k,len(L)) if L[j][3]]; ch=[c for c in ch if c[1]]; print(' rears',ch[:1],flush=True)
e.close()
