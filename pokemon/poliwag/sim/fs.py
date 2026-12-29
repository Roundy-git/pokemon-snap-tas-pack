import sys,math,pickle,struct,ctypes as ct,numpy as np
sys.path[:0]=['/tmp/w/emu','/srv/pw/s']
FL=ct.CDLL('/srv/pw/s/rast.so'); dp=ct.POINTER(ct.c_double); fp=ct.POINTER(ct.c_float); bp=ct.POINTER(ct.c_ubyte)
M={}
for i in range(4): M.update(pickle.load(open('/srv/pw/s/mk%d.p'%i,'rb')))
terr=M.pop('terrain'); keep=[]; ID={}
for i,((a,t),(m,g)) in enumerate(sorted(M.items())):
    m=m.copy(); c=(np.array(g)&0x400!=0).astype('u1').copy(); keep+=[m,c]; FL.setm(i,m.ctypes.data_as(fp),len(m)); FL.setmc(i,c.ctypes.data_as(bp)); ID[(a,round(t*2))]=i
TR=terr[0].copy(); TC=(np.array(terr[1])&0x400!=0).astype('u1').copy(); FL.sett(TR.ctypes.data_as(fp),len(TR),TC.ctypes.data_as(bp))
FL.settol.argtypes=[ct.c_double]; FL.setk.argtypes=[ct.c_double]; FL.sete.argtypes=FL.setoff.argtypes=[ct.c_double]*2; FL.setk(.4); FL.sete(0,0)
FL.eval2.argtypes=[dp,ct.c_double,ct.c_double,ct.c_int,ct.POINTER(ct.c_int),dp,ct.POINTER(ct.c_int),bp]
def ev(E,yaw,pit,mons):
    """mons: [(anim,time,x,y,z,yaw)] block coords"""
    n=len(mons); D=np.array([m[2:6] for m in mons],'f8'); s=(ct.c_int*n)(*[ID[(m[0],round(m[1]*2))] for m in mons]); o=(ct.c_int*(5*n))(); E=np.array(E,'f8')
    FL.eval2(E.ctypes.data_as(dp),yaw,pit,n,s,D.ctypes.data_as(dp),o,None); return np.array(o).reshape(n,5)
def look(p):
    v=struct.unpack('>6f',p[8:32]); d=[v[i+3]-v[i] for i in range(3)]; return v[:3],math.atan2(d[0],d[2]),math.asin(d[1]/math.sqrt(sum(x*x for x in d)))
def of(p,n=4):
    import oracle; out=[]
    for i in range(n):
        w=struct.unpack('>I',p[0x20+24*i:0x24+24*i])[0]; t,x,y,z,yw=oracle.getpk(p,i); out.append((w>>13&63,t,x,y,z,yw))
    return out
if __name__=='__main__':
    P=open('/srv/bz/w/pw.csv.photos','rb').read()[:0x3a0]; E,y,pt=look(P); print(E,y,pt,of(P)); print(ev(E,y,pt,of(P)))
    m=M[(0,40.)][0]; print({(a,t):[round(float(v)) for v in (M[(a,float(t))][0][...,1].min(),M[(a,float(t))][0][...,1].max(),np.ptp(M[(a,float(t))][0][...,0]),M[(a,float(t))][0][...,0].mean(),M[(a,float(t))][0][...,2].mean())] for a in(0,1,2) for t in range(0,56,5)})
