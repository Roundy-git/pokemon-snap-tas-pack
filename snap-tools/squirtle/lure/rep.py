import pickle,json,subprocess,struct,os
from g11 import *
P=[e for f in('all.p','s2.p') for e in pickle.load(open('/tmp/w/pool/'+f,'rb'))]; C={e[0]['tag']:e[0] for e in P}
jobs=[]
for t in('g1012_5','g511_14','g505_9','g1007_4'):
    for m in('n','s','s2'): jobs.append((t,m,dict(C[t],tag=f'Q{t}{m}')))
act=[];q=list(jobs)
import time
while q or act:
    act=[p for p in act if p.poll() is None]
    while q and len(act)<4: t,m,c=q.pop(0); act.append(subprocess.Popen(['timeout','60','xvfb-run','-a','python3','lure.py',json.dumps(c)],env={**os.environ,**({'ARP_SKIP':'1'} if m!='n' else {})},stdout=subprocess.DEVNULL)); time.sleep(.3)
    time.sleep(.2)
for t,m,c in jobs:
    q=[p for p in pickle.load(open(f"/tmp/w/{c['tag']}.ph",'rb')) if ok(p)]; s=[z['score'] for z in prun(q)]; L=pickle.load(open(f"/tmp/w/{c['tag']}.sq",'rb')); L0=pickle.load(open(f"/tmp/w/{t}.sq",'rb')); d=next((a[0] for a,b in zip(L,L0) if a!=b),None); print(t,m,'max',max(s),'first diff from search run at frame',d)
p=pickle.load(open('/tmp/w/g505_9.ph','rb'))[8]; blank=lambda p,i:p[:0x20+24*i]+struct.pack('>I',0xffffffff)+p[0x24+24*i:]
e4=p[0x20+24*4:0x38+24*4]; r5=p[:0x20]+e4+p[0x38:]; r5=blank(r5,4)
r=prun([p,r5,blank(p,4)]); print('five photo / D replaced by last & dropped / last dropped',[(z['score'],z['same'],z['clr'][:5]) for z in r])
