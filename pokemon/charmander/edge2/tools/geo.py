import sys; sys.path[:0]=['/srv/sim/s','/srv/bz/score','/srv/sim/c']
import ctypes as ct,numpy as np,pickle,time,math
S=ct.CDLL('/srv/sim/c/libann.so'); _b=ct.create_string_buffer(open('/srv/sim/c/ram4.bin','rb').read(),0x800000); S.init(_b,ct.c_uint32(0x802fba88)); S.ground.restype=ct.c_double; S.ground.argtypes=[ct.c_double,ct.c_double,ct.c_void_p,ct.POINTER(ct.c_int)]
FB={0x007F66,0x00FF00,0x337FB2,0x4CCCCC,0x7F6633,0x7F667F,0xFF0000,0xFF4C19,0xFF7FB2}
def ground(x,z):
    t=ct.c_int(); h=S.ground(x-7000,z+1000,None,ct.byref(t)); return h,(t.value&0xffffff) not in FB     # block 4 coordinates
CI=[(math.cos(a),math.sin(a)) for a in np.arange(0,6.28,math.pi/8)]
def okr(x,z,r): return ground(x,z)[1] and all(ground(x+r*c,z+r*s)[1] for c,s in CI)
def edge(x,z):
    for r in range(4,140,4):
        if not okr(x,z,r): return r
    return 140
C=np.load('/srv/sim/c/cart.npz'); E4=C['E']-np.array([-7000,0,1000.]); P4=C['P']
def eye(p): return np.array([np.interp(p,P4,E4[:,i]) for i in range(3)])
JY=[56.0,56.0,55.9,55.8,55.7,55.6,55.4,55.2,55.0,54.8,54.5,54.3,54.1,53.8,53.6,53.4,53.2,53.0,52.9,52.8,52.7,52.6,52.5,52.5,52.4,52.4,52.4,52.4,52.4,52.4,52.4,52.5,52.5,52.5,52.6,52.6,52.6,52.6,52.6,52.7,52.7,52.9,52.4,51.4,50.1,48.6,47.0,45.6,44.5,43.9,43.9,45.4,48.8,53.9,60.3,67.7,75.8,84.3,92.9,101.2,108.7,115.2,120.6,125.1,128.7,131.4,133.5,134.9,135.6,135.8,135.4,133.9,131.6,128.3,124.2,119.3,113.5,107.0,99.7,91.7,82.9,74.5,67.3,61.2,56.2,52.3,49.3,47.3,46.0,45.6,45.9,46.9,48.4,50.5,53.0,56,56,56,56,56,56]
JZ=[-7.5,-7.4,-7.2,-6.9,-6.4,-5.8,-5.2,-4.5,-3.7,-2.9,-2.1,-1.3,-0.5,0.3,1.1,1.8,2.4,2.9,3.4,3.7,3.9,4.0,4.1,4.2,4.3,4.4,4.5,4.6,4.6,4.7,4.8,4.8,4.9,4.9,5.0,5.0,5.1,5.1,5.1,5.1,5.1,5.1,5.1,5.1,5.1,5.0,5.0,5.0,4.9,4.9,4.8,4.7,4.4,4.0,3.4,2.8,2.2,1.4,0.6,-0.2,-1.1,-2.0,-2.8,-3.6,-4.4,-5.1,-5.8,-6.4,-6.8,-7.2,-7.4]+[-7.5]*14+[-6.8,-5.2,-3.3,-1.7,-1.0,-1.5,-2.7,-4.3,-5.8,-7.0]+[-7.5]*6
def cen(q):
    x,y,z=q['pos']; h,b=(JY[int(q['time'])],JZ[int(q['time'])]) if q['anim']==8 else (56,-7.5); return np.array([x+b*math.sin(q['yaw']),y+h,z+b*math.cos(q['yaw'])])
