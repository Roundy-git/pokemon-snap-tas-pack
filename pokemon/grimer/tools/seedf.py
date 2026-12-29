from emu import *
e=Emu('/tmp/w/jpcave.z64','sf'); s=[None]
def cb(e):
    if e.f==700: s[0]=e.mem.copy()
    if e.f==760:
        a=s[0]; b=e.mem.copy(); i=np.nonzero(a!=b)[0]; v=a[i].astype(np.uint32).copy(); t=b[i]
        for k in range(3000):
            v=v*np.uint32(0x343FD)+np.uint32(0x269EC3); h=np.nonzero(v==t)[0]
            for q in h: print('SEED',hex(0x80000000+int(i[q])*4),'steps',k+1)
            if len(h): break
        e.stop()
e.run(cb)
