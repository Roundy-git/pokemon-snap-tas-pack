import pickle,json,shutil,math
from g2 import go
C={}
for f in 'UQPJFG':
    p=pickle.load(open(f'/tmp/w/pool/{f}.p','rb')); p=p['pool'] if isinstance(p,dict) else p
    for e in p: c=e['c'] if isinstance(e,dict) else e[0]; C[c['tag']]=c
B=pickle.load(open('/tmp/w/pl2_72.p','rb')); K=pickle.load(open('/tmp/w/bank.p','rb')); js=[];seen=[]
for b in B:
    t,k=b[1][0]
    if (t,k) in seen or t not in C or b[0]<4900: continue
    seen.append((t,k)); js.append(dict(C[t],tag=f'Z{len(js)}',save=k,src=[t,k])); print(b[0],b[2]['clr'][:5],(t,k),'cart',round(K[(t,k)][1][0]),b[1][1])
    if len(js)>=8: break
go(js,'final.py',quiet=True); OK={}
for c in js:
    L=pickle.load(open(f"/tmp/w/{c['tag']}.sq",'rb')); k=c['save']; r=next(r for r in L if r[0]==k); w=K[tuple(c['src'])]; e=max(math.dist((r[2][n][0],r[2][n][2]),w[0][n]) for n in 'ABCE'); print(c['tag'],c['src'],'state error',round(e,1),'cart',round(r[1][0]),round(w[1][0]))
    if e<1: shutil.copy(f"run_{c['tag']}/state/{c['tag']}.st",'/tmp/w/'); OK[c['tag']]=tuple(c['src'])
pickle.dump(OK,open('/tmp/w/zst.p','wb'))
