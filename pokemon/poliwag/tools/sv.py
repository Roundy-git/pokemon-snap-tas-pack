import sys; sys.path.insert(0,'/srv/pw/s'); sys.path.insert(0,'/tmp/w/emu')
from S import *; import oracle
C.eval2.argtypes=[ct.c_void_p,ct.c_double,ct.c_double,ct.c_int,ct.c_void_p,ct.c_void_p,ct.c_void_p,ct.c_int]; C.setid
IDX={k:i for i,k in enumerate(sorted(M))}
P0=open('/srv/bz/w/pw.csv.photos','rb').read()[:0x3a0]; W0={0:0x01e00034,1:0x01e02035,2:0x01e04036}
# m: list of (anim,t,x,y,z,yaw), main first
def ev(E,y,p,m):
    e=np.array(E,'f8'); D=np.array([[a[2],a[3],a[4],a[5]] for a in m],'f8').copy(); st=np.array([IDX[(a[0],round(a[1]*2)/2)] for a in m],'i4'); o=np.zeros(20,'i4')
    C.eval2(e.ctypes.data,y,p,len(m),st.ctypes.data,D.ctypes.data,o.ctypes.data,0); f=[];pt=[]
    o=o.reshape(4,5)
    for q in o:
        tot=q[0]*q[2]/q[1] if q[1] else q[0]*4.; tot=max(tot,q[2]); cl=q[3]; f.append(200+800*(min(cl,768)-4)/764 if cl>=4 else 0); pt.append(min(1,cl/tot) if tot>0 else 0)
    if pt[0]<.65 or not o[0][4]: return f[0]*pt[0]*.5,o[:,3]
    return 2*(f[0]*pt[0]+(1200 if m[0][0]==2 else 1000))+sum(a*b for a,b in zip(f[1:],pt[1:])),o[:,3]
def opt(E,m,y=1.8,p=.46,w=.12,n=4):
    b=(0,)
    for r in range(n):
        for i in range(-4,5):
            for j in range(-4,5):
                a=(y+w*i/4,min(.785,p+w*j/4)); s,c=ev(E,*a,m)
                if s>b[0]: b=(s,*a,c.tolist())
        if len(b)<3: return (0,y,p,[])
        y,p=b[1:3]; w*=.4
    return b
def rec(E,y,p,m):
    E=np.array(E)-O; d=20*np.array([math.cos(p)*math.sin(y),math.sin(p),math.cos(p)*math.cos(y)]); P=oracle.setf(P0,8,*E,*(E+d))
    for i in range(12):
        b=struct.pack('>I5f',W0[m[i][0]],m[i][1],m[i][2]-O[0],m[i][3],m[i][4]-O[2],m[i][5]%6.28318) if i<len(m) else struct.pack('>I5f',0xfff80000,0,0,0,0,0)
        P=P[:0x20+24*i]+b+P[0x38+24*i:]
    return P
