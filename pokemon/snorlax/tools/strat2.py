from ns import *; from sl import aim_px; import ctypes as C
tag,PX,PY,XP=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]); cpo=int(sys.argv[5]) if len(sys.argv)>5 else 1; REC=len(sys.argv)>6
A=0x80; e=Emu('/mnt/project-files/Pokemon Snap (USA).z64'); b=Bot(e); st=dict(ix=0,iy=0,P=None,F=None,D=None); FR=[]
if cpo>1:
    h=C.c_void_p(); e.core.ConfigOpenSection(b'Core',C.byref(h)); v_=C.c_int(cpo); e.core.ConfigSetParameter(h,b'CountPerOp',1,C.byref(v_))
def cb(e):
    if e.f==5: e.load('s4.st')
    if e.f<8: return
    S=snap(e); l=e.f; v=0; x=y=0; z=False; n=-9; q=[q for q in S['p'] if q['id']==143]
    if not q: e.btn.value=0; return
    q=q[0]; E=S['eye']; d8=q['ud'][32]==0x8017bb20
    if 10<=l<13: v|=0x100
    if not st['F'] and l>20 and E[0]>=XP: st['F']=l; st['xf']=E[0]
    F=st['F']
    if F and l<F+3: v|=CD
    if d8 and st['D'] is None: st['D']=q['t']
    if d8 and q['t']>=19: n=round((q['t']-19.4)/.4)
    if F and l>=F+8:
        z=l>=F+62
        if n<14 or st['P'] is None and n<14:
            at,_=aim_px(E,SP,PX,PY); d=[at[i]-E[i] for i in range(3)]; cy,cp=b.view(S); ey=wrap(math.atan2(d[0],d[2])-cy); ep=math.asin(d[1]/20)-cp
            g=500 if z else 170
            if abs(ey)<.06: st['ix']=max(-40,min(40,st['ix']+ey*20))
            if abs(ep)<.06: st['iy']=max(-40,min(40,st['iy']+ep*20))
            cl=lambda q:int(max(-80,min(80,round(q)))); x=cl(-ey*g-st['ix']); y=cl(-ep*g-st['iy'])
        if n in(2,3,8,9,14,15,20,21): v|=A
        if n>=14 and not st['P']: st['P']=l; st['i']=(E[0],q['t'],l-F)
    v|=((x&255)<<16)|((y&255)<<24)|(0x20 if z else 0); e.btn.value=v
    if REC:
        w=C.c_int();h=C.c_int(); e.v.ReadScreen2(None,C.byref(w),C.byref(h),0); bf=(C.c_ubyte*(w.value*h.value*3))(); e.v.ReadScreen2(bf,C.byref(w),C.byref(h),0)
        FR.append((bytes(bf),w.value,h.value,E[0],q['t'] if d8 else None,n,v))
    if st['P'] and l-st['P']==25:
        pickle.dump([e.rd(0x800B0598+0x3a0*i,0x3a0) for i in range(4)],open(f'/tmp/w/fin_{tag}.p','wb')); print(tag,'flute x %.1f'%st['xf'],'dance starts',st['D'],'shot x %.2f t %.1f, %d frames after'%st['i'])
        if REC: pickle.dump(FR,open(f'/tmp/w/fr_{tag}.p','wb'))
        e.stop()
    if l>420: print(tag,'none',st); e.stop()
e.run(cb)
