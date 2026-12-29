# slow finish (no turbo) from just after the pair photo. args seed secs params.json out
import dg; from dg import *; from bot import *; import shutil,json
sd=int(sys.argv[1]); TL=float(sys.argv[2]); G=json.loads(sys.argv[3]); random.seed(sd); PH=0x800B0598
SF=G['states']; K0=G.get('k0',-7)
e=Emu('/tmp/w/snap.z64','sl%d'%sd); [shutil.copy('/tmp/w/'+s,e.R+'state/') for s in SF]; b=Bot(e); R=[]; st={}; t0=time.time()
GX,GY=6.25e-4,3.75e-4
def cl(v): v=int(round(max(-80,min(80,v)))); return v if abs(v)>=6 else 0
def new():
    r=lambda k:random.randint(*G[k]); p=dict(s=random.choice(SF),c1=r('c1'),sep=r('sep'),bn=r('bn'),bd=r('bd'),zg=r('zg'),dy=random.gauss(G.get('oy',0),G['sy']),dp=random.gauss(G.get('op',0),G['sp']),ap=G.get('ap',171)+random.choice(G.get('aj',[0])))
    st.clear(); st.update(k=K0,p=p,log=[],inp=[],n=0); e.btn.value=0; e.load(p['s'])
def cb(e):
    if e.f==2: new(); return
    if e.f<3: return
    st['k']+=1; k=st['k']; p=st['p']; v=0; S=snap(e); y,pt=b.view(S); c2=p['c1']+p['sep']; sb=c2+14; z=sb+p['bn']+p['zg']
    if k==60: st['ph']=e.rd(PH,60*0x3a0)
    if p['c1']<=k<p['c1']+3 or c2<=k<c2+3: v|=G.get('cb',0x100)
    if sb<=k<sb+p['bn']: v|=(p['bd']&255)<<16
    if k>=z: v|=0x20
    if k>=z+6 and k<p['ap']:
        E=S['eye']; D=[x for x in S['p'] if x['id']==51]
        ey=wrap(math.atan2(1137-E[0],1462.78-E[2])-.0072+p['dy']-y)-G.get('dr',0); ep=-.007+p['dp']-pt
        x=cl(-ey/GX); yy=cl(-ep/GY)
        if abs(ey/GX)<80 and 0<abs(round(ey/GX))<6: x=-int(math.copysign(12,ey))
        if abs(ep/GY)<80 and 0<abs(round(ep/GY))<6: yy=-int(math.copysign(12,ep))
        v|=((x&255)<<16)|((yy&255)<<24)
    if p['ap']<=k<p['ap']+2: v|=0x80
    e.btn.value=v; st['inp'].append(v); M=0x80366BA4; mb=e.w(M+8)
    if k%10==0 or k>=p['ap']-3: st['log'].append((k,round(e.w(mb)+e.rf(M),5),round(e.rf(M+4),4),round(y,5),round(pt,5),S['eye']))
    if k>=p['ap']+8:
        n=e.rd(PH,60*0x3a0); ch=[i for i in range(60) if n[i*0x3a0:(i+1)*0x3a0]!=st['ph'][i*0x3a0:(i+1)*0x3a0]]
        R.append((p,st['log'],n[ch[-1]*0x3a0:(ch[-1]+1)*0x3a0] if ch else None,st['inp']))
        if time.time()-t0>TL: e.stop(); pickle.dump(R,open(sys.argv[4]+'%d.p'%sd,'wb'))
        else: new()
e.run(cb); print(len(R))
