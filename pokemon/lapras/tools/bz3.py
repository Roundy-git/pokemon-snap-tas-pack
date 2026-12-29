from ride import *
lg,X=pickle.load(open('/srv/lp/ride1.p','rb'))
r=Ride('r2','/srv/bz/w/p2.State',X=X); e=r.e; W='/srv/bz/w/'; n0=len(lg); D=[]; pb=0; saved=0
while True:
    m=r.mt(); l=r.ls()
    if int(m)!=pb: print('blk',int(m),l,r.idx(),flush=True); pb=int(m)
    if m>=5.9: break
    if m>=5.4 and not saved: e.save(W+'p3.State'); pickle.dump((lg+r.log[1:],r.X),open('/srv/lp/ride2.p','wb')); saved=1
    tgt=None
    if m>5.35:
        L=r.scan()
        if 5 in L and m>5.4: tgt=r.at(L[5],up=430)
        if l%8==0: D.append((l,round(m,3),r.S['eye'],[(k,round(p['t'],1),bool(p['flags']),[round(q) for q in p['P']]) for k,p in L.items()],[round(math.degrees(v),1) for v in r.B.view(r.S)],tgt and round(math.degrees(tgt[0]),1)))
        if m>5.6 and l%60==0: e.shot(W+'r2_%d.png'%l)
    r.step('Z',tgt)
for d in D[::8]: print(d[0],d[1],[k[:3] for k in d[3]],d[4],d[5])
pickle.dump(D,open('/srv/lp/D3.p','wb')); e.close()
