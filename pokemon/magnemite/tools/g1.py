from lib import *
e=Biz('g1'); e.load('/srv/bz/w/mag/d_3_4.State'); out=[]; last=None; e.step()
t0=time.time()
while time.time()-t0<100:
    e.step(); s=st(e); 
    if s['k']<0: break
    if e.n%4==0: out.append((s,poks(e,(81,82,101))))
    k=(s['k'],int(s['p']*20))
    if k!=last: last=k; e.save('/srv/bz/w/mag/n_%d_%02d.State'%k); print(e.n,s['ls'],s['k'],round(s['p'],4),round(s['c'],3),[round(q) for q in s['eye']],[(p[0],[round(q) for q in p[1]],p[2]) for p in poks(e,(81,82,101))],flush=True)
    if s['k']==4 and len(out)%100==0 and not os.path.exists('ram4.bin') if False else 0: pass
pickle.dump(out,open('g1.p','wb')); e.close()
