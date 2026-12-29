from B import *
import pickle
L=lines(); e=Biz('t1',secs=110); e.step(); e.load('/srv/bz/w/M8400.State'); out=[]; pr=None; n=int(sys.argv[1]) if len(sys.argv)>1 else 340
for i in range(8400,8400+n):
    e.step(*L[i]); c=cart(e); s=stars(e)
    k=ndraw(pr,c['seed']) if pr is not None else 0; pr=c['seed']; out.append((i,c,s,k))
pickle.dump(out,open('t1.p','wb')); e.close()
D={d['fr']:d for d in pickle.load(open('ref.p','rb'))}
for i,c,s,k in out[::20]:
    r=D.get(i+1) or D.get(i); print(i,c['T'],r and (r['fr'],r['T']),[round(x-y,2) for x,y in zip(c['eye'],r['eye'])],'draws',k,{a[1]:round(v['yaw'],2) for a,v in s.items()})
print([(i,k) for i,c,s,k in out if k][:200])
