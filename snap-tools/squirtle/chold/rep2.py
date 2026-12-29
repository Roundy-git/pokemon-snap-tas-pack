import pickle,json,subprocess,os,time,struct
from g11 import ok
from oraclev import *
P=pickle.load(open('/tmp/w/pool/R.p','rb'))['pool']; T=sorted(P,key=lambda e:-e['s']); F=sorted(P,key=lambda e:-e['f5']); S=[]
for e in T[:4]+F[:7]:
    if e['c']['tag'] not in [x['c']['tag'] for x in S]: S.append(e)
S=S[:8]; act=[]; q=list(S)
def shots(t): return [int(x.split(',')[0][1:]) for x in open(f'/tmp/w/{t}.txt') if 'shot' in x]
while q or act:
    act=[p for p in act if p.poll() is None]
    while q and len(act)<4: e=q.pop(0); t=e['c']['tag']; k=shots(t); act.append(subprocess.Popen(['timeout','60','xvfb-run','-a','python3','final.py',json.dumps(dict(e['c'],tag='V'+t,shots=[x+d for x in k[:9] for d in(1,2,3)]))],stdout=open(f'/tmp/w/V{t}.txt','w'))); time.sleep(.3)
    time.sleep(.2)
for e in S:
    t=e['c']['tag']; L=pickle.load(open(f'/tmp/w/V{t}.ph','rb')); I=[i for i,p in enumerate(L) if ok(p)]; r=prun([L[i] for i in I]); b=max(range(len(r)),key=lambda i:r[i]['score']); x=r[b]; print(t,e['c']['from'],'search',e['s'],'five',e['f5'],'| rendered best',x['score'],'same',x['same'],'clr',x['clr'][:5],'photo',I[b],'frame',shots('V'+t)[b] if len(shots('V'+t))==len(I) else shots('V'+t))
