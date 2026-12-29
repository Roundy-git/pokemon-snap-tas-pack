import sys,random,shutil,time,json; from emu import *; from c2 import *; from bot import T2
tag=sys.argv[1]; R=random.Random(tag); e=Emu('/tmp/w/snap.z64',tag); B=T2(e); shutil.copy('cave0.st',e.R+'state/')
st=dict(t=-1,run=0,hit=0,act=0); TT=time.time(); res=[]; mx=[]
def start(e): 
    e.load('cave0.st'); st.update(t=0,mode=R.choice(['none','pester','apple','mix','photo']),who=R.choice([0,1]),ev=0,changed=0,last=None,ext=[[9e9,-9e9,9e9,-9e9,9e9,-9e9] for _ in range(4)])
def cb(e):
    if e.f<3: return
    if st['t']<0: return start(e)
    st['t']+=1; t=st['t']; b=0
    if t==4: e.ww(0x80040F40,R.getrandbits(32))
    if t<8 or t%2: e.btn.value=e.btn.value if t>8 else 0; return
    S=snap(e); g=sorted([p for p in S['p'] if p['id']==88],key=lambda p:p['obj']); eye=S['eye']
    if st['last'] and abs(eye[2]-st['last'])>2500 and t>700: st['changed']=1
    st['last']=eye[2]
    if any(p['id']==89 for p in S['p']): st['ev']=1
    if not st['changed'] and len(g)==4:
        for i,p in enumerate(g[:2]):
            x=st['ext'][i]; P=p['P']
            for k in range(3): x[2*k]=min(x[2*k],P[k]); x[2*k+1]=max(x[2*k+1],P[k])
    if st['mode']!='none' and t>300 and len(g)>st['who']:
        T=list(g[st['who']]['P']); T[1]+=80
        z=B.solve(S,T) if st['mode']!='photo' else None
        if z:
            b,ey,ep=B.track(S,*z)
            if t%40<6: b|={'pester':0x40,'apple':0x80,'mix':0x40 if (t//40)%2 else 0x80}[st['mode']]
        elif st['mode']=='photo':
            d=[T[i]-eye[i] for i in range(3)]; b,_,_=B.aim(S,math.atan2(d[0],d[2]),math.asin(d[1]/math.sqrt(sum(q*q for q in d)))); b|=0x20|(0x80 if t%30<6 else 0)
    e.btn.value=b
    if st['changed'] or t>1000 :
        res.append((st['mode'],st['who'],st['ev'],[[round(v) for v in x] for x in st['ext'][:2]])); st['run']+=1
        if time.time()-TT>float(sys.argv[2]): e.stop()
        else: start(e)
import math
e.run(cb); json.dump(res,open(tag+'.fz','w')); print(tag,len(res))
