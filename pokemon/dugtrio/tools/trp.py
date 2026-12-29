# many schedules from s1122: log mt,cp at the look frames. args seed secs
import random,json
from bot import *; import shutil,pickle
sd=int(sys.argv[1]); TL=float(sys.argv[2]); random.seed(sd); e=Emu('/tmp/w/snap.z64','tp%d'%sd); shutil.copy('/tmp/w/s1122p.st',e.R+'state/'); M=0x80366BA4; R=[]; st={}; t0=time.time(); G=json.loads(sys.argv[3]) if len(sys.argv)>3 else {}
def new():
    p=dict(c1=random.randint(*G.get('c1',[24,40])),sep=random.randint(*G.get('sep',[15,19])),gs=random.choice([0,1,2]),gl=random.randint(*G.get('gl',[18,32])),g2=random.randint(0,6),z=random.randint(75,110),sn=random.randint(*G.get('sn',[0,0])),sd=random.choice([-80,80]),bn=random.randint(*G.get('bn',[0,0])),bd=random.choice(G.get('bd',[80])),bs=random.randint(*G.get('bs',[13,13])))
    if 'zr' in G: p['z']=p['c1']+p['sep']+p['bs']+p['bn']+random.randint(*G['zr']); 
    c2=p['c1']+p['sep']; g=[{0:(c2+12,p['gl']),1:(110,p['gl']),2:(4,p['gl'])}[p['gs']],(p['c1']+7,p['g2'])]
    st.clear(); st.update(p=p,g=g,c2=c2,k=0,out=[]); e.btn.value=0; e.load('s1122p.st')
def cb(e):
    if e.f==2: new(); return
    if e.f<3: return
    st['k']+=1; k=st['k']+2; p=st['p']; v=0x1000
    for s,n in st['g']:
        if s<=k<s+n: v=0
    if p['c1']<=k<p['c1']+3 or st['c2']<=k<st['c2']+3: v|=0x100
    if p['c1']+5<=k<p['c1']+5+p['sn']: v|=(p['sd']&255)<<16
    if st['c2']+p['bs']<=k<st['c2']+p['bs']+p['bn']: v|=(p['bd']&255)<<16
    if k>=p['z']: v|=0x20
    e.btn.value=v
    if k>=168:
        b=e.w(M+8); S=snap(e); d=[(x['ud'][32],round(x['t'],2)) for x in S['p'] if x['id']==51]
        st['out'].append((k,e.w(b)+e.rf(M),e.rf(M+4),d[0],S['eye']))
    if k>=174:
        R.append((p,st['out'])); 
        if time.time()-t0>TL: e.stop(); pickle.dump(R,open('/tmp/w/trp%d.p'%sd,'wb'))
        else: new()
import json
e.run(cb); print(len(R))
