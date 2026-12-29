import ctypes as ct,numpy as np,math,shutil,os
class GW:
    """one planner per walker (own copy of the library)"""
    n=0
    def __init__(s,tx,tz,rad,box,seg=144,R=130.,turn=.1,idl=72,g=10.,ny=60,yaw=None):
        GW.n+=1; f='/tmp/m/gw_%d_%d.so'%(os.getpid(),GW.n); shutil.copy('/tmp/m/libgw.so',f); s.L=L=ct.CDLL(f); os.remove(f); d=ct.c_double; s.dp=ct.POINTER(d)
        L.init(b'/tmp/m/ram.bin'); L.ok.argtypes=[d,d]; L.walk.argtypes=[s.dp,ct.c_int,ct.c_int,d,d]; L.q.restype=L.val.restype=d; L.q.argtypes=[s.dp,ct.c_int]; L.val.argtypes=[s.dp]
        L.dp.argtypes=[d,d,ct.c_int,ct.c_int,d,ct.c_int,d,d,d,ct.c_int,d,d,ct.c_int,ct.c_int]
        L.setyaw.argtypes=[d,d]; L.setyaw(*(yaw or (0.,99.)))
        L.vt.restype=d; L.vt.argtypes=[s.dp]; L.loadv.argtypes=[ct.c_char_p,d,d,ct.c_int,ct.c_int,d,ct.c_int,ct.c_int,d,d,ct.c_int]
        W,H=int((box[1]-box[0])/g)+1,int((box[3]-box[2])/g)+1; fn=('/tmp/m/V_%s.bin'%'_'.join(str(round(v,2)) for v in (tx,tz,rad,*box,seg,R,turn,idl,g,ny,*(yaw or ())))).encode()
        s.fn,s.box,s.W,s.H,s.idl=fn,box,W,H,idl; s.R,s.turn,s.seg=R,turn,seg
        if os.path.exists(fn): L.loadv(fn,box[0],box[2],W,H,g,ny,seg,R,turn,idl); s.R,s.turn,s.seg=R,turn,seg; return
        L.dp(box[0],box[2],int((box[1]-box[0])/g)+1,int((box[3]-box[2])/g)+1,g,ny,tx,tz,rad,seg,R,turn,idl,300); L.savev(fn)
        s.R,s.turn,s.seg=R,turn,seg
    def a(s,p): return np.array(p,'f8')
    def q(s,p,act): v=s.a(p); return s.L.q(v.ctypes.data_as(s.dp),act)
    def val(s,p): v=s.a(p); return s.L.vt(v.ctypes.data_as(s.dp))
    def walk(s,p,ch,n=None): v=s.a(p); k=s.L.walk(v.ctypes.data_as(s.dp),ch,n or s.seg,s.R,s.turn); return k,v
if __name__=='__main__':
    import time; t=time.time()
    a=GW(1250,-150,150,(500,2900,-1200,800)); print('G1',a.val((2457,-585,4.81)),[a.q((2457,-585,4.81),k) for k in(-1,0,1,2)],time.time()-t)
    b=GW(770,1560,50,(650,2300,1100,1950)); print('G2',b.val((1801,1588,4.53)),[b.q((1801,1588,4.53),k) for k in(-1,0,1,2)])
    # check against log: beh2 T522 (1833,1548,2.54)-> T666 (1926,1547,1.68)
    for ch in range(3): print(ch,b.walk((1832,1548,2.54),ch))
    for ch in range(3): print(ch,a.walk((2457.3,-585.4,-1.47),ch))
