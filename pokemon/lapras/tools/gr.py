import json,os
from kn import *
def ch(c,N,i0):
    s=[[60,4,128],[140,4,128]]; f=200
    for i in range(c): s.append([f,4,0xB0<<24]); f+=30
    s+=[[f,4,128],[f+80,4,128]]; f+=80+254
    for i in range(N): s+=[[f,3,16],[f+40,4,0xB0<<24],[f+60,4,0xB0<<24],[f+90,4,128]]; f+=300
    a=dict(tag='g%d_%d'%(c,i0),load='lab.st',sched=s,end=f+10)
    if i0: a['i0']=i0
    o=subprocess.run(['xvfb-run','-a','python3','men.py',json.dumps(a)],capture_output=True,text=True,timeout=300).stdout
    D=[tuple(map(int,x)) for x in re.findall(r'\((\d+), (\d+), (\d+)\)',o)]; out=[]; p=0
    for f_,ls,i in D:
        if ls<=p or not out: out.append(i)
        if ls<={1:196,3:212,5:306}[c]: out[-1]=i
        p=ls
    return out
def pm(J):
    with ThreadPoolExecutor(4) as x: return list(x.map(lambda j:ch(*j),J))
if __name__=='__main__':
    N={0:''}  # idx -> shortest seq
    def add(k,s):
        if k not in N or len(N[k])>len(s): N[k]=s
    S=[(1,10,0),(3,3,0),(5,3,0)]; nm={1:'T',3:'R',5:'V'}
    for j,o in zip(S,pm(S)):
        for q,i in enumerate(o): add(i,nm[j[0]]*(q+1))
    print(N)
    for rnd,mx in((1,8),):
        J=[(c,max(1,mx-len(s)-1) if c==1 else min(2,mx-len(s)-1),i) for i,s in list(N.items()) if s and len(s)<=(7 if rnd==1 else 3) for c in(1,3,5) if nm[c]!=s[-1]]
        J=[(c,min(n,6),i) for c,n,i in J if n>0]
        for j,o in zip(J,pm(J)):
            for q,i in enumerate(o): add(i,N[j[2]]+nm[j[0]]*(q+1))
    json.dump(sorted((len(s),i,s) for i,s in N.items()),open('nodes.json','w')); print(len(N)); print(sorted((len(s),i,s) for i,s in N.items())[:40])
