import sys,os,ctypes as ct,numpy as np,math,pickle
# offline check: simulator variants against recorded clean frames
import rr; from rr import cr
def load_variant(f):
    X=ct.CDLL(f); from thr import _b
    X.init(_b,ct.c_uint32(0x802fba88)); X.setcart(*cr._P); X.setcart2(cr._r.ctypes.data_as(ct.c_void_p),cr._s.ctypes.data_as(ct.c_void_p)); X.mkgrid(); return X
V=[load_variant(f) for f in sys.argv[2:]]; D=sys.argv[1].split(',')
for d in D:
    C=np.frombuffer(pickle.load(open('at_%s.dat'%d,'rb')),cr.SM).copy()
    for X,f in zip(V,sys.argv[2:]):
        z=C[:1].copy(); out=[]
        for g in C[1:]:
            X.run(z.ctypes.data_as(ct.c_void_p),int(g['T'])-int(z[0]['T'])); e=[math.hypot(a['x']-b['x'],a['z']-b['z']) for a,b in zip(g['c'],z[0]['c'])]
            ap=[min([math.dist(a['p'],b['p']) for b in z[0]['a'][:z[0]['na']] if b['on']] or [99]) for a in g['a'][:g['na']] if a['on'] and a['fly']<2 and a['p'][1]>0]; da=[round(float(a['at']-b['at'])) for a,b in zip(g['c'],z[0]['c'])]
            out.append('%d:%.1f/%.1f%s'%(g['T'],max(e),max(ap or [0]),da if any(da) else ''))
        print(d,f,' '.join(out))
