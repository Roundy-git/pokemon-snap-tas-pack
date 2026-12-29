# fam.py world pats seed secs tag : take one family of rides after another (last knock over assumed), solve the real Pester Ball, tune with the real camera on the exact simulator
from tune import *; import tune as TU
wf,pat,seed,secs,TG=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4]),sys.argv[5]; w=ldw(wf); w.nrand=0; bb=bytes(w); t0=time.time(); F_=C.c_float.in_dll(AL,'FEK'); C.c_float.in_dll(AL,'QMIN').value=3.1; C.c_float.in_dll(AL,'QMAX').value=3.4; k=seed*10000; best=0; DF='/srv/v/famdone_%s.txt'%TG; rr=random.Random(seed)
def nxt():
    done=set(open(DF).read().split('\n')) if os.path.exists(DF) else set()
    for f in sorted(sum([glob.glob('/srv/v/pool/'+p) for p in pat.split(',')],[]),key=lambda f:-int(f.split('_')[-3])):
        o=pickle.load(open(f,'rb')); a=[tuple(x) for x in o[1]]; key='%s|'%os.path.basename(wf)+','.join('%d/%d/%d'%(round(x[2]/12),round(x[3]/12),round((x[1]+x[6])/12)) for x in a)
        if key not in done: open(DF,'a').write(key+'\n'); return os.path.basename(f),o,a
while time.time()-t0<secs-60:
    q_=nxt()
    if not q_: break
    f,o,a=q_; w2=cpw(w); ok=1
    for x in a: ok=ok and AL.doact(co.c,C.byref(w2),C.byref(Act(*x)))
    if not ok: continue
    C_=[]; bk=o[3]
    for _ in range(6):
        k+=1; F_.value=400; on(False); r=anneal(w2,1,None,1.2,k,250,1); F_.value=0; q=(r[1],r[2]); 
        TU.w=w; b=en(a+q[0],0,max(30,q[1]),0,0,0,(-4,0,4,8)); 
        if b[0]: C_.append((b[0],a+q[0],b[2],b[5]))
    if not C_: print(f,'no throw',flush=True); continue
    C_.sort(reverse=True); c=C_[0]; k+=1; r=tune(bb,c[1],c[2],22,k,15); s=[round(c[0]),round(r[3])]
    if r[3]>5600: k+=1; r2=tune(bb,r[1],r[2],50,k,10); r=max(r,r2,key=lambda z:z[3]); s.append(round(r[3]))
    if r[3]>5660: k+=1; r2=tune(bb,r[1],r[2],90,k,8); r=max(r,r2,key=lambda z:z[3]); s.append(round(r[3]))
    pickle.dump((r[0],r[1],r[2],r[3]),open('/srv/v/pool/%s_%05d_%d_%d.p'%(TG,r[3],seed,k),'wb')); print('%4ds'%(time.time()-t0),f,o[0],'->',s,r[0],flush=True)
print('done')
