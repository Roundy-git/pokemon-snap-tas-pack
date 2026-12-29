# ref.py pats seed secs tag : tune found rides on the exact simulator with the real camera turn
from tune import *
pats,seed,secs,TG=sys.argv[1].split(','),int(sys.argv[2]),float(sys.argv[3]),sys.argv[4]; t0=time.time(); DF='/srv/v/refdone_%s.txt'%TG; k=seed*10000; best=0
def sg(o): return o[3]+'|'+','.join('%d/%d/%d'%(round(x[2]/10),round(x[3]/10),round((x[1]+x[6])/10)) for x in o[1])
while time.time()-t0<secs-25:
    done=set(open(DF).read().split('\n')) if os.path.exists(DF) else set(); q_=None
    for f in sorted(sum([glob.glob('/srv/v/pool/'+p) for p in pats],[]),key=lambda f:-int(f.split('_')[-3])):
        o=pickle.load(open(f,'rb'))
        if sg(o) not in done: q_=o; open(DF,'a').write(sg(o)+'\n'); break
    if not q_: time.sleep(2); continue
    w=ldw(o[3]); w.nrand=0; b=bytes(w); k+=1; r=tune(b,o[1],o[2],20,k,15); s=[round(r[3])]
    if r[3]>5550 and secs-(time.time()-t0)>50: k+=1; r2=tune(b,r[1],r[2],40,k,10); r=max(r,r2,key=lambda z:z[3]); s.append(round(r[3]))
    if r[3]>5650 and secs-(time.time()-t0)>70: k+=1; r2=tune(b,r[1],r[2],60,k,8); r=max(r,r2,key=lambda z:z[3]); s.append(round(r[3]))
    if r[3]: pickle.dump((r[3],r[1],r[2],o[3]),open('/srv/v/pool/%s_%05d_%d_%d.p'%(TG,r[3],seed,k),'wb'))
    best=max(best,r[3]); print('%4d'%(time.time()-t0),seed,o[0],'->',s,o[3],'n',len(r[1]),'bt',r[2],flush=True)
