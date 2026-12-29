import sys,json,shutil; from bot import *
a=json.loads(sys.argv[1]); tag=a['tag']; e=Emu('/tmp/w/snap.z64','da'+tag); shutil.copy('/tmp/w/'+a['load'],e.R+'state/'); L=[]; M=0x80366BA4; b=Bot(e); F=lambda x:struct.unpack('>I',struct.pack('>f',x))[0]
def yw(e,p):
    s=e.w(e.w(p["obj"]+0x48)+0x4c); k=e.rd(s,3); c=s+4
    for t in k:
        if t==2: return e.rf(c+12)
        c+=0x10 if t in(1,3) else 0
    return 0.
RC=(1735.3,-1103.0)
def cb(e):
    if e.f==4: e.load(a['load']); return
    if e.f<8: return
    S=snap(e); v=0
    for x,y,k in a.get('in',[]):
        if x<=e.f<y: v|=k
    if 'look' in a and e.f>=a['look']:
        yaw=math.atan2(RC[0]-S['eye'][0],RC[1]-S['eye'][2]); q,ey,ep=b.aim(S,yaw+a.get('ly',0),0.); v|=q
    e.btn.value=v
    g=[(p['obj']&0xfffff,p['P'],yw(e,p),p["t"],p['ud'][32]) for p in S['p'] if p['id']==75 and p['P'][0]<3000 and p['P'][1]<3000]
    L.append((e.f,e.rf(M),e.rf(M+4),S['eye'],b.view(S),g,e.rf(0x802D2BF4),e.w(0x802D2C08),e.w(0x80040F40)))
    if e.f in a.get('shots',[]): e.shot(f'/tmp/w/sh/{tag}_{e.f:05d}.png')
    if str(e.f) in a.get('save',{}): e.save(a['save'][str(e.f)])
    if e.f>=a['end']: e.stop()
e.run(cb); pickle.dump(L,open(f'/tmp/w/da_{tag}.p','wb'))
for l in L[::a.get('ev',15)]: print(l[0],round(l[1],3),round(l[2],2),[round(x) for x in l[3]],[round(math.degrees(x)) for x in l[4]],[( [round(x) for x in g[1]],round(math.degrees(g[2])),round(g[3],1),hex(g[4])[-5:]) for g in l[5]],round(math.degrees(l[6]),1),l[7])
