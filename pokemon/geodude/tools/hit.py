# teleport a thrown ball onto Geodude WHO, log every logic state after hit
from bot import *
import shutil
TH=int(sys.argv[3]);tag,who=sys.argv[1],sys.argv[2]; e=Emu('/tmp/w/snap.z64','h'+tag); shutil.copy('/tmp/w/emu/run_ra/state/r01600.st',e.R+'state/'); L=[]; st={}
def setpos(e,do,P):
    s=e.w(do+0x4c)
    if s:
        k=e.rd(s,3); c=s+4
        for t in k:
            if t==1:
                for i in range(3): e.wr(c+4+4*i,struct.pack('>f',P[i]))
            c+=0x14 if t==2 else 0x10
    else:
        for i in range(3): e.wr(do+0x1c+4*i,struct.pack('>f',P[i]))
def its(e):
    o=e.w(0x8004A9E8+16); r=[]
    while o and len(r)<20:
        do=e.w(o+0x48)
        if do>>24==0x80: r.append((o,do,pos(e,do)[0]))
        o=e.w(o+4)
    return r
def cb(e):
    if e.f==4: e.load('r01600.st'); return
    if e.f<8: return
    S=snap(e); v=0; g=[p for p in S['p'] if p['id']==74 and p['P'][0]>4500 or p['id']==74 and hex(p['obj'])[-5:] in('ed818','f1398')]
    if TH<=e.f<TH+3: v|=0x40   # B button = pester
    e.btn.value=v
    I=its(e)
    G=[p for p in g if hex(p['obj'])[-5:]==who][0]
    if TH+3<e.f<TH+40 and I and 'h' not in st:
        for o,do,P in I: setpos(e,do,(G['P'][0],G['P'][1]+float(sys.argv[4]),G['P'][2]))
    if G['P'][0]!=st.get('x',G['P'][0]) and 'h' not in st and e.f>TH+4: st['h']=e.f; print('hit at',e.f)
    st['x']=G['P'][0]
    L.append((e.f,e.w(0x80040CF4),[(hex(p['obj'])[-5:],p['P'],p['Y'],p['t'],p['ud'][0:68]) for p in g],S['eye'],e.rf(0x80366BA4),e.rf(0x80366BA8),len(I)))
    if e.f>=(520 if who=='f1398' else 640): e.stop()
e.run(cb); pickle.dump(L,open('/tmp/w/hit_%s.p'%tag,'wb'))

r=[(l[1],)+[(q[1],yw,q[3],q[4]) for q in l[2] if q[0]==who for yw in [q[2]]][0] for l in L if any(q[0]==who for q in l[2])]
last=None
for i,x in enumerate(r):
    if i and abs(x[1][0]-r[i-1][1][0])>.01 or (i and i%12==0 and x[1][0]!=5069.1): 
        if i%4==0 and L[i][0]>TH: print(L[i][0],x[0],[round(c,1) for c in x[1]],round(x[2],3),round(x[3],2))
