from ev import *; import shutil,time
def mkstate():
    one(dict(tag='ms',end=960,save={"864":"stR.st"},blkend=9)); shutil.copy('/tmp/w/emu/run_ms/state/stR.st','/tmp/w/stR.st')
    L,ev=pickle.load(open('/tmp/w/rt/ms.p','rb')); r=[x for x in L if x['f']==864][0]; pickle.dump((r['i'],r['s'],r['ls'],r['mt']),open('/tmp/w/stR.idx','wb')); print(r)
if not os.path.exists('/tmp/w/stR.st'): mkstate()
I=pickle.load(open('/tmp/w/stR.idx','rb')); t0=time.time(); A=[]
for d in 'FS':
    for x in range(1750,1996,8):
        A.append(dict(tag='w%s%d'%(d,x),load='stR.st',idx=[I[0],I[1]],lb=[[x,x+4,128]]+([[1722,1724,256]] if d=='S' else []),blkend=6))
R=many(A); out=[]
for a,(L,ev) in zip(A,R):
    b,r=summ(L,ev)
    if 5 not in b: print(a['tag'],b); continue
    o=max(best(r,b[5][0],200,900)); out.append((a['tag'],b[4],b[5],[(x[0],x[4]) for x in r if x[0]>2 and x[1]=='hid'],[round(q) for q in o])); print(*out[-1])
print(time.time()-t0); pickle.dump(out,open('/srv/lp/sw1.p','wb'))
