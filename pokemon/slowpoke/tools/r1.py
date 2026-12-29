from lib import *
R=sys.argv[1]=='R'; tag='r1'+sys.argv[1]; e=Biz(tag,secs=170); e.step(); e.load('/srv/bz/w/r0.State'); L=[]; lk=None; n=0; t0=time.time(); stop=float(sys.argv[2])
while time.time()-t0<100:
    e.step('R' if R else ''); n+=1
    if n%8==0:
        s=st(e); q=pokes(e); L.append((s,[(p['id'],p['P'],p['Y'],p['t'],p['flags']) for p in q]))
        if s['k']!=lk: lk=s['k']; print(n,s,flush=True); print('   ',[(p['id'],[round(v) for v in p['P']]) for p in q])
    if n%400==0: e.save('/srv/bz/w/%s_%d.State'%(tag,n)); print('save',n,s['T'],s['k'],round(s['p'],3),flush=True)
    if s['k']+s['p']>stop if n>8 else 0: break
pickle.dump(L,open('/srv/bz/s/%s.p'%tag,'wb')); print('end',n,s); e.close()
