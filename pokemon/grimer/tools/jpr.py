import sys,json,shutil,math,struct; from emu import *; from bot import Bot
a=json.loads(sys.argv[1]); tag=a['tag']; e=Emu('/tmp/w/jpcave.z64',tag); B=Bot(e); D=math.pi/180; st={'g':None,'ex':None}
def P(e,s): return [e.rf(s+8+4*i) for i in range(3)]
def cb(e):
    if e.f<150: return
    if st['g'] is None:
        m=e.mem; r=[]
        for x,z in((2457.3,-585.4),(1801.4,1588.0),(-648.7,3039.9),(1322.1,3523.8)):
            for w in np.nonzero((m[2:]>0)&(np.abs(m.view('f4')[2:]-x)<60))[0]:
                s=int(w+2)*4-8
                if abs(e.rf(s+16)-z)<60 and int(m[s>>2])>>8==0x010203: r.append(0x80000000+s); break
        print(tag,'grimers',[hex(s) for s in r],[[round(v) for v in P(e,s)] for s in r],flush=True); st['g']=r
        if a.get('seed'): e.ww(int(a['sa'],16),a['seed'])
    g=[P(e,s) for s in st['g']]; b=0
    if e.f<a.get('trk',1040):
        if st['ex'] is None: st['ex']=[[9e9,-9e9,9e9,-9e9,9e9,-9e9] for _ in g]
        for x,p in zip(st['ex'],g):
            for k in range(3): x[2*k]=min(x[2*k],p[k]); x[2*k+1]=max(x[2*k+1],p[k])
    if a.get('flip')==e.f:
        s=st['g'][1]+8; v=e.w(s); e.ww(s,v^0x04000000); print('flip',hex(v),e.rf(s) if 0 else struct.unpack('>f',struct.pack('>I',v^0x04000000))[0],flush=True)
    if a.get('aim') and e.f>500:
        c=e.w(0x8036d140); E=[e.rf(c+0x3c+4*i) for i in range(3)]; Q=[e.rf(c+0x48+4*i) for i in range(3)]; T=g[0]
        d=[T[i]-E[i] for i in range(3)]; d[1]+=70; h=math.hypot(d[0],d[2])
        b,_,_=B.aim(dict(eye=E,at=Q),math.atan2(d[0],d[2])-8*D,math.atan2(d[1],h)-10*D)
        if e.f>600: b|=0x20
        if e.f>=a['from'] and e.f%a['every']==0: print(e.f,[round(v) for v in E],[[round(v) for v in p] for p in g[:2]],flush=True); e.shot(f'/tmp/w/sh/{tag}_{e.f:05d}.png')
    e.btn.value=b
    if e.f>=a['end']:
        print(tag,'range',[[round(v) for v in x] for x in st['ex']],flush=True); e.stop()
e.run(cb)
