# index after V^a then T^b
import json,subprocess,re
from concurrent.futures import ThreadPoolExecutor
def chain(c,N,i0,tag):
    s=[[60,4,128],[140,4,128]]; f=200
    for i in range(c): s.append([f,4,0xB0<<24]); f+=30
    s+=[[f,4,128],[f+80,4,128]]; f+=80+251
    for i in range(N): s+=[[f,3,16],[f+40,4,0xB0<<24],[f+60,4,0xB0<<24],[f+90,4,128]]; f+=300
    a=dict(tag=tag,load='lab.st',sched=s,end=f+10); 
    if i0: a['i0']=i0
    o=subprocess.run(['xvfb-run','-a','python3','men.py',json.dumps(a)],capture_output=True,text=True,timeout=300).stdout
    D=[tuple(map(int,x)) for x in re.findall(r'\((\d+), (\d+), (\d+)\)',o)]; r=[]; last=i0
    for f_,ls,i in D:
        if ls<=(212 if c==5 else 196): last=i; r.append((f_,i))
    # last index per load
    out=[]; 
    for j,(f_,i) in enumerate(r):
        if j==len(r)-1 or r[j+1][0]-f_>100: out.append(i)
    return out
if __name__=='__main__':
    V=chain(5,4,0,'kv'); print(V); K={}
    # pause at ls ~ after first V draw(304): +1 may already be drawn
    with ThreadPoolExecutor(4) as x: R=list(x.map(lambda j:chain(1,14,j[1],'kt%d'%j[0]),enumerate([0]+V)))
    for a,(v,t) in enumerate(zip([0]+V,R)): K[a]=[v]+t; print(a,K[a])
    json.dump(K,open('kn.json','w'))
