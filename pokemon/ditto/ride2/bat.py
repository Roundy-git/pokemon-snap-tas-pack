# bat.py start back n : ride different good plans of one start, then value the real game state by the picture (even steps around the photo)
import sys,subprocess,glob,os,pickle
from concurrent.futures import ThreadPoolExecutor
n,back,N=sys.argv[1],sys.argv[2],int(sys.argv[3]); seen=set(); F=[]
for f in sorted(glob.glob('pool6/*_%s_*.p'%n),reverse=True):
    o=pickle.load(open(f,'rb')); k=tuple(tuple(int(q)//4 for q in a) for a in o[1])
    if k in seen or f.split('_')[-1]=='1.p': continue
    seen.add(k); F.append(f)
F=F[:N]
def go(a):
    j,f=a; t='z%d'%j; r=subprocess.run('timeout 100 python3 r4.py %s %s %s > %s.log 2>&1; timeout 60 python3 bv.py %s'%(f,t,back,t,t),shell=True,capture_output=True,text=True); print(t,f,r.stdout.strip()[:400],r.stderr[-200:],flush=True)
with ThreadPoolExecutor(4) as p: list(p.map(go,enumerate(F)))
