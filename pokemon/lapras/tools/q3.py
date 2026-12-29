import json,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
def go(c):
    s=[[60,4,128],[140,4,128]]; f=200
    for i in range(c): s.append([f,4,0xB0<<24]); f+=30
    s+=[[f,4,128],[f+80,4,128]]; f+=470
    # valley/river: mash start then quit
    s+=[[x,3,16] for x in range(f-100,f-99+0,10)]
    s+=[[f-20,3,16],[f+20,4,0xB0<<24],[f+50,4,128],[f+130,4,128],[f+230,4,128],[f+330,4,128],[f+410,4,128]]
    a=dict(tag='q3%d'%c,gfx=1,load='lab.st',sched=s,end=f+500,shots=list(range(f-60,f+500,40)))
    return subprocess.run(['xvfb-run','-a','python3','men.py',json.dumps(a)],capture_output=True,text=True,timeout=170).stdout
print(go(5)[-900:])
