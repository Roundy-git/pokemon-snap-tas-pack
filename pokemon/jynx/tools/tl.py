import sys; sys.path.insert(0,'/tmp/w/emu')
from bot import *; import shutil
# timeline: src, tag, press list "p:btnhex" by progress, sampled
src,tag=sys.argv[1:3]; ev=[(float(a.split(':')[0]),int(a.split(':')[1],0)) for a in sys.argv[3].split(',')]; R=float(sys.argv[4]); end=float(sys.argv[5]); cv=float(sys.argv[6]) if len(sys.argv)>6 else None
e=Emu('/tmp/w/snap.z64',tag); shutil.copy('/tmp/w/'+src,e.R+'state/'); M=0x80366BA4; L=[]; t0=time.time(); h=[0,0]; last=[None]
def cb(e):
    if e.f==2: e.load(src); return
    if e.f<6: return
    S=snap(e); b=e.w(M+8); k=e.w(b) if b>>24==0x80 else -1; p=k+e.rf(M); v=0x1000 if p<R else 0
    if cv is not None: e.ww(M+4,struct.unpack('>I',struct.pack('>f',cv))[0])
    if ev and p>=ev[0][0] and h[0]==0: h[:]=[4,ev.pop(0)[1]]
    if h[0]>0: v|=h[1]; h[0]-=1
    else: h[0]=min(0,h[0]+1) if h[0]<0 else 0
    if h[0]==0 and v&0xfff&~0x1000: h[0]=-30
    e.btn.value=v
    J=[(q['id'],[round(x,1) for x in q['P']],round(q['Y'] or 0,3),q['t'],q['flags']&1,hex(q['ud'][32])) for q in S['p'] if q['id'] in(124,144,601)]
    L.append((k,e.rf(M),e.rf(M+4),S['eye'],S['at'],e.w(0x80040CF4),J))
    if p>=end or time.time()-t0>70: e.stop()
e.run(cb); pickle.dump(L,open('/tmp/w/%s.p'%tag,'wb')); print(tag,len(L),L[5][:6],L[-1],time.time()-t0)
