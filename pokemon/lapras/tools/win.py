import json,subprocess,re,sys
from concurrent.futures import ThreadPoolExecutor
def go(j):
    c,ls,i0=j; s=[[60,4,128],[140,4,128]]; f=200
    for i in range(c): s.append([f,4,0xB0<<24]); f+=30
    s+=[[f,4,128],[f+80,4,128]]; f0=f+80+{3:532-370,1:0}[c]  # frame of ls 180
    f=f0+(ls-180)//2; s+=[[f,2,16],[f+40,4,0xB0<<24],[f+60,4,0xB0<<24],[f+90,4,128]]
    a=dict(tag='w%d_%d'%(c,ls),load='lab.st',sched=s,end=f+290)
    if i0: a['i0']=i0
    o=subprocess.run(['xvfb-run','-a','python3','men.py',json.dumps(a)],capture_output=True,text=True,timeout=100).stdout
    D=[tuple(map(int,x)) for x in re.findall(r'\((\d+), (\d+), (\d+)\)',o)]; p=0; k=0; last=None
    for f_,l,i in D:
        if l<=p: return ls,last,'retried'
        p=l; last=i
    return ls,last,'no retry'
J=[(3,l,0) for l in (240,270,290,300,306,312,320,340,360,376,382,388,396,420,440)]
with ThreadPoolExecutor(3) as x:
    for r in x.map(go,J): print(r)
