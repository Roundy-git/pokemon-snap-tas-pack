from B import *
r=sys.argv[1]; I=pickle.load(open('/tmp/cl/st/A1.root','rb')); e=Biz('fi'+r,secs=110); seen={}; tr={}; t0=time.time(); lg=[]
for n,(b,x,y) in enumerate(I,1):
    if n<=330: e.step(b,x,y)
    else: e.step('R' if r=='R' else '')
    if n==330: e.save('/srv/st/S0%s.State'%r); pickle.dump(I[:n],open('/tmp/cl/st/S0.root','wb'))
    if n<180 or not e.w(0x80366BAC) or e.w(0x80382C30)>>24!=0x80: continue
    c=cart(e); P=pokes(e,None); lg.append((n,c,P))
    if n%60==0: print(n,c['T'],round(c['blk']+c['p'],3),round(c['lat'],2),[round(v) for v in c['eye']],flush=True)
    for m in P:
        if seen.get(m['o'])!=m['id']:
            seen[m['o']]=m['id']
            if m['id'] in(90,91,1020,603,79,80,1003,60,54): print('  new',n,m['id'],m['beh'],round(m['x']),round(m['y']),round(m['z']),hex(m['o']),'path',hex(e.w(m['u']+0xe8)),flush=True)
        if m['id'] in(90,91,603): tr.setdefault((m['o'],m['id']),[]).append((n,round(m['x']),round(m['y']),round(m['z'])))
    if time.time()-t0>100 or c['blk']+c['p']>2.6: break
for k,v in tr.items(): print(hex(k[0]),k[1],v[::40],v[-1])
pickle.dump(lg,open('first_%s.p'%r,'wb')); e.close()
