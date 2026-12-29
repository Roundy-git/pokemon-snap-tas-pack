# real inputs from s1122: schedule, zoom, steer to a target aim, press A. args seed secs mode
import dg; from dg import *; from bot import *; import shutil,json
sd=int(sys.argv[1]); TL=float(sys.argv[2]); mode=sys.argv[3]; random.seed(sd)
e=Emu('/tmp/w/snap.z64','sh%d'%sd); shutil.copy('/tmp/w/s1122p.st',e.R+'state/'); M=0x80366BA4; PH=0x800B0598
C=[c for i in range(4) for c in pickle.load(open(f'/tmp/w/cand{i}.p','rb'))]; b=Bot(e); R=[]; st={}; t0=time.time()
AK=json.loads(sys.argv[4]) if len(sys.argv)>4 else {}
SC=[C[5][0][3],C[2][0][3],C[10][0][3]]; TG=[(2.2747,.0157),(2.2712,-.007),(2.2754,-.0066)]
if mode!='log': SC,TG=pickle.load(open(mode,'rb'))
GX,GY=AK.get('gx',6.25e-4),AK.get('gy',3.75e-4)
def new():
    i=0; r=lambda m:random.randint(-m,m); H=float(sys.argv[5]); m=int(H*2); p=dict(c1=38+r(m),sep=18+r(m),gs=0,gl=26+r(m),g2=max(0,1+r(m)),bn=9+r(m),bd=55+int(random.gauss(0,3*H)),bs=77+r(m),sn=0,sd=80); p['z']=p['c1']+p['sep']+p['bs']+p['bn']+1; c2=p['c1']+p['sep']; g=[{0:(c2+12,p['gl']),1:(110,p['gl']),2:(4,p['gl'])}[p['gs']],(p['c1']+7,p['g2'])]
    j=0 if mode=='log' else random.gauss(0,.0003); st.clear(); st.update(i=i,p=p,g=g,c2=c2,k=0,log=[],tg=(random.gauss(0,.002),-.0066+random.gauss(0,.002)),q=[],inp=[],ap=171+(random.choice([-1,0,0,1]) if H>0 else 0)); e.btn.value=0; e.load('s1122p.st')
def cl(v): v=int(round(max(-80,min(80,v)))); return v if abs(v)>=6 else 0
def cb(e):
    if e.f==2: new(); return
    if e.f<3: return
    st['k']+=1; k=st['k']+2; p=st['p']; v=0x1000; S=snap(e); y,pt=b.view(S); LAG=AK.get('lag',0)
    if k==60: st['ph']=e.rd(PH,60*0x3a0)
    for s,n in st['g']:
        if s<=k<s+n: v=0
    if p['c1']<=k<p['c1']+3 or st['c2']<=k<st['c2']+3: v|=0x100
    if st['c2']+p['bs']<=k<st['c2']+p['bs']+p['bn']: v|=(p['bd']&255)<<16
    if k>=p['z']: v|=0x20
    sx=sy=0
    if k>=p['z']+AK.get('d',6) and k<st['ap']:
        pend=st['q'][-LAG:] if LAG else []; ey=wrap(math.atan2(1137-812.0,1462.78-1742.86)-.0068+st['tg'][0]-y)+sum(a for a,_ in pend)*GX-.00876*(LAG+1); ep=st['tg'][1]-pt+sum(a for _,a in pend)*GY
        sx=cl(-ey/GX); sy=cl(-ep/GY)
        if abs(ey/GX)<80 and 0<abs(round(ey/GX))<6: sx=-int(math.copysign(12,ey))
        if abs(ep/GY)<80 and 0<abs(round(ep/GY))<6: sy=-int(math.copysign(12,ep))
        v|=((sx&255)<<16)|((sy&255)<<24)
    st['q'].append((sx,sy))
    if st['ap']<=k<st['ap']+2: v|=0x80
    e.btn.value=v; st['inp'].append(v)
    if k>=p['z']-2:
        d=[round(x['t'],2) for x in S['p'] if x['id']==51]; st['log'].append((k,round(y,5),round(pt,5),sx,sy,d[0] if d else None,[round(q,2) for q in S['eye']]))
    if k>=st['ap']+8:
        n=e.rd(PH,60*0x3a0); ch=[i for i in range(60) if n[i*0x3a0:(i+1)*0x3a0]!=st['ph'][i*0x3a0:(i+1)*0x3a0]]
        R.append((st['i'],st['tg'],st['log'],ch,n[ch[-1]*0x3a0:(ch[-1]+1)*0x3a0] if ch else None,st['inp']))
        if time.time()-t0>TL or mode=='log' and len(R)>=3: e.stop(); pickle.dump(R,open('/tmp/w/shh%d.p'%sd,'wb'))
        else: new()
e.run(cb); print(len(R))
