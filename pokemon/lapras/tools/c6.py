import json,subprocess
from concurrent.futures import ThreadPoolExecutor
D=0x80<<24  # placeholder stick down
def go(n):
    s=[[60,4,128],[140,4,128]]; f=190
    for i in range(n): s.append([f,4,0xB0<<24]); f+=30   # dpad down
    s+=[[f,4,128],[f+80,4,128]]
    a=dict(tag='c6%d'%n,load='lab.st',sched=s,end=f+800,every=f+790 if 0 else 2000)
    a['every']=0; a['shotat']=f+795
    o=subprocess.run(['xvfb-run','-a','python3','men.py',json.dumps(a)],capture_output=True,text=True,timeout=300).stdout
    return n,f,[l for l in o.split('\n') if l.startswith('(')]
import sys
def run(n):
    s=[[60,4,128],[140,4,128]]; f=200
    for i in range(n): s.append([f,4,0xB0<<24]); f+=30
    s+=[[f,4,128],[f+80,4,128]]
    a=dict(tag='c6%d'%n,load='lab.st',sched=s,end=f+1100,shots=[f-5,f+500,f+840])
    o=subprocess.run(['xvfb-run','-a','python3','men.py',json.dumps(a)],capture_output=True,text=True,timeout=300).stdout
    return n,f,[l for l in o.split('\n') if l.startswith('(')]
with ThreadPoolExecutor(3) as x:
    for n,f,l in x.map(run,range(1,7)): print(n,f,l[0][:400] if l else None)
