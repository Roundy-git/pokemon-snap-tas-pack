import json; from bot import *; import shutil
a=json.loads(sys.argv[1]); tag=a['tag']; e=Emu('/tmp/w/snap.z64',tag); shutil.copy('/tmp/w/'+a['load'],e.R+'state/')
if a.get('cpo'):
    h=C.c_void_p(); e.core.ConfigOpenSection(b'Core',C.byref(h)); e.core.ConfigSetParameter(h,b'CountPerOp',1,C.byref(C.c_int(a['cpo'])))
M=0x80366BA4; L=[]; B=Bot(e); u0=[None]; t0=time.time()
def cb(e):
    if e.f==2: e.load(a['load']); return
    if e.f<5: return
    S=snap(e); v=0; u=e.w(0x80040CF4)
    if u0[0] is None: u0[0]=u-10
    f=(u-u0[0])/2     # game time in ideal frames
    for x,n in a['R']:
        if x<=f<n: v|=0x1000
    if f>a.get('look',870): w,ey,ep=B.aim(S,-1.46,0.0); v|=w
    e.btn.value=v; b=e.w(M+8); k=e.w(b) if b>>24==0x80 else -1
    L.append((f,k+e.rf(M),e.rf(M+4),S['eye'],[(p['P'],round(p['t'],1)) for p in S['p'] if p['obj']&0xfffff==0xedd88],[(p['P'],hex(p['ud'][32])) for p in S['p'] if p['id']==125]))
    for k,n in a.get('save',{}).items():
        if f==float(k): e.save(n)
    if f>=a['end'] or time.time()-t0>70: e.stop()
e.run(cb); pickle.dump(L,open('/tmp/w/%s.ds'%tag,'wb')); 
last=None; st=[]
for i in range(10,len(L)):
    s=abs(L[i][1]-L[i-1][1])<1e-6
    if s!=last: st.append((L[i][0],round(L[i][1],5),'stop' if s else 'go')); last=s
print(tag,'ef',len(L),st[-9:]); print({int(l[0]):round(l[1],4) for l in L if l[0]in(832,850,870,900,950,990,1001)}, L[-1][3:5])
