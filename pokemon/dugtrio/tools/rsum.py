import sys,glob,re,json; sys.path.insert(0,'/tmp/w/emu')
from oracle import *
t=sys.argv[1]; T=sorted(glob.glob(f'/tmp/w/nb{t}?_*.arg')); R=[]
for f in T:
    n=os.path.basename(f)[2:-4]; l=open(f'/tmp/w/nb{n}.log').read(); p=f'/tmp/w/nb_{n}.p'; R.append((n,json.load(open(f)),len(re.findall(r'hit',l)),len(re.findall(r'SHOT \d ',l)),re.findall(r'AT SHOT \d+ (\S+) (\S+)',l),pickle.load(open(p,'rb'))[1] if os.path.exists(p) else None))
S=[]; q=iter(prun([r[5] for r in R if r[5]]))
for r in R:
    x=next(q) if r[5] else {'score':0,'same':0}; S.append(x['score']); print(r[0],x['score'],x['same'],'hit',r[2],'photos',r[3],r[4],{k:r[1][k] for k in('fs','sep','uo','shot','tt','ph')})
S.sort(); print(len(S),'median',S[len(S)//2],{x:sum(s>=x for s in S) for x in(4700,4800,4830,4860,4880)})
