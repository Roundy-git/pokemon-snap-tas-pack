from ns import *; from sl import aim_px
from PIL import Image
tag,PX,PY,FL,cpo=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),1
e=Emu('/mnt/project-files/Pokemon Snap (USA).z64'); b=Bot(e); st=dict(ix=0,iy=0,P=None); O=1950; FR=[]
def cb(e):
    if e.f==5: e.load('s4.st')
    if e.f<8: return
    S=snap(e); l=e.f+0; v=0; q=[q for q in S['p'] if q['id']==143]
    if q:
        q=q[0]; E=S['eye']; d8=q['ud'][32]==0x8017bb20; n=round((q['t']-19.4)/.4) if d8 and q['t']>=19 else -9
        if FL<=l<FL+3: v|=CD
        if n<14:
            at,_=aim_px(E,SP,PX,PY); d=[at[i]-E[i] for i in range(3)]; cy,cp=b.view(S); ey=wrap(math.atan2(d[0],d[2])-cy); ep=math.asin(d[1]/20)-cp
            z=l>=FL+65; g=500 if z else 170
            if abs(ey)<.06: st['ix']=max(-40,min(40,st['ix']+ey*20))
            if abs(ep)<.06: st['iy']=max(-40,min(40,st['iy']+ep*20))
            cl=lambda q:int(max(-80,min(80,round(q)))); x=cl(-ey*g-st['ix']); y=cl(-ep*g-st['iy'])
        else: x=y=0; z=True
        v|=((x&255)<<16)|((y&255)<<24)|(0x20 if z else 0)
        if n in(14,15): v|=A
        if n==14 and not st['P']: st['P']=e.f; print(tag,'shot x',E[0],'t',q['t'],'f',e.f)
        w=C.c_int();h=C.c_int(); e.v.ReadScreen2(None,C.byref(w),C.byref(h),0); bf=(C.c_ubyte*(w.value*h.value*3))(); e.v.ReadScreen2(bf,C.byref(w),C.byref(h),0)
        FR.append((bytes(bf),w.value,h.value,E[0],q['t'] if d8 else None,n,v))
    e.btn.value=v
    if st['P'] and e.f-st['P']==25: pickle.dump([e.rd(0x800B0598,0x3a0)],open(f'/tmp/w/fin_C{tag}.p','wb'))
    if (st['P'] and e.f-st['P']>=30) or e.f>400: pickle.dump(FR,open(f'/tmp/w/fr_{tag}.p','wb')); e.stop()
A=0x80
import ctypes as C
e.run(cb)
