import json
from bot import *
import random
sd=int(sys.argv[1]); random.seed(sd); TL=float(sys.argv[2]); box=json.loads(sys.argv[3]) if len(sys.argv)>3 else [-1990,-1800,600,800,0,45]
e=Emu('/mnt/project-files/Pokemon Snap (USA).z64'); R=[]; st={}; t0=time.time()
N={0x801949a0:'idle',0x801906a0:'walk',0x80191ae0:'run',0x80192c20:'greet',0x80198bf0:'hitA',0x8019c270:'hitP',0x80195a70:'down',0x80197a00:'getup',0x8019a950:'eat',0x80196070:'DANCE'}
CLf,CRt=0x200,0x100
def new():
    global b; b=T2(e); st.clear(); st.update(k=0,a=(random.uniform(box[0],box[1]),random.uniform(box[2],box[3])),r=random.uniform(box[4],box[5]),thr=None,seen=[],ran=0,land=None,ct=-9,noise=(random.gauss(0,.0),0)); e.btn.value=0; e.load('pre_ok.st')
def cb(e):
    if e.f==5: new(); return
    if e.f<6: return
    st['k']+=1; k=st['k']
    if k<5: return
    S=snap(e); by={hex(q['obj'])[-5:]:q for q in S['p']}; mb=by.get('2a910'); m2=by.get('04830'); off=(0,0,0) if m2['P'][0]<1000 else (3000,0,-2000)
    w=lambda P:[P[0]-off[0],P[1],P[2]-off[2]]; E=S['eye']; P=w(mb['P']); an=N.get(mb['ud'][32],'?'); v=0
    if st['thr'] is None:
        from hm import ground
        T=[st['a'][0],0,st['a'][1]]; g=ground(T[0],T[2]); T=[T[0]+off[0],(g[0] if g else 260),T[2]+off[2]]
        r=b.solve(S,T)
        if r:
            v,ey,ep=b.track(S,*r)
            if k-st['ct']<9: v=0
            elif abs(ey)>1.0: v=CLf if ey>0 else CRt; st['ct']=k
            elif k>=28+st['r'] and abs(ey)<.03 and abs(ep)<.03: v|=A; st['thr']=(k,[round(x) for x in w(E)],[round(x) for x in P],an,b.cur(S))
    else:
        it=[w(x) for x in items(e)]
        if it: st['land']=it[0]
    e.btn.value=v
    if an=='run': st['ran']+=1; st['last']=[round(x) for x in P]
    done=(st['ran'] and an not in('run',)) or k>210 or an in('hitA','eat') or(st['thr'] is None and k>100)
    if done:
        R.append(dict(ap=st['a'],thr=st['thr'],land=st['land'],stop=[round(x) for x in P],end=an,ran=st['ran'],k=k))
        if time.time()-t0>TL: pickle.dump(R,open(f'/tmp/w/apl_{sd}.p','wb')); e.stop()
        else: new()
e.run(cb); print(len(R),time.time()-t0)
