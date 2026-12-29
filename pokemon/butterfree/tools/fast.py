import sys; sys.path.insert(0,'/srv/bz/bfw')
from opt import *; import ctypes as ct
FL=ct.CDLL('/srv/bz/bfw/rast2.so'); dp=ct.POINTER(ct.c_double); fp=ct.POINTER(ct.c_float)
M={}
for i in range(4): M.update(pickle.load(open('/srv/bz/bfw/mesh%d.p'%i,'rb')))
g0=pickle.load(open('/srv/bz/bfw/o1.p','rb'))[0][1]; PA,YA=PT['A'].at(g0['A'][0]); PA=PA-O; PA[1]+=g0['A'][1]
keep=[]; ID={}
def loc(tr,pos,yaw):
    c,s=math.cos(yaw),math.sin(yaw); v=tr.astype('f8')-pos; return np.stack([v[...,0]*c-v[...,2]*s,v[...,1],v[...,0]*s+v[...,2]*c],-1).astype('f4').copy()
terr=M.pop('terrain'); M.pop('Cref')
for i,((a,t),v) in enumerate(M.items()):
    m=loc(v[0],PA,YA); keep.append(m); FL.setm(i,m.ctypes.data_as(fp),len(m)); ID[(a,int(round(float(t)*4)))]=i; mc=(np.array(v[1])&0x400!=0).astype('u1').copy(); keep.append(mc); FL.setmc(i,mc.ctypes.data_as(ct.POINTER(ct.c_ubyte)))
TR=np.delete(terr[0],[24,25],0).copy(); terr=(TR,list(np.delete(np.array(terr[1]),[24,25])));
KK=pickle.load(open('/srv/bz/bfw/K.p','rb')); KT={k:float(np.mean([u/max(v,1) for u,v in x])) for k,x in KK.items()}
TC=(np.array(terr[1])&0x400!=0).astype('u1').copy(); FL.sett(TR.ctypes.data_as(fp),len(TR),TC.ctypes.data_as(ct.POINTER(ct.c_ubyte)))
FL.settol.argtypes=[ct.c_double]; FL.setk.argtypes=[ct.c_double]; FL.sete.argtypes=FL.setoff.argtypes=[ct.c_double]*2; FL.setk(.4); FL.sete(0,0)
FL.eval2.argtypes=[dp,ct.c_double,ct.c_double,ct.c_int,ct.POINTER(ct.c_int),dp,ct.POINTER(ct.c_int),ct.POINTER(ct.c_ubyte)]
r10=lambda x:int((x+5)/10)*10
PB=[1000,900,800,700,600,500,500,350,200,100,50,10]
def fast(g,hold=None):
    E=np.array(eye(g['s'],g['lat'])-O,'f8'); D=np.zeros((3,4)); s=(ct.c_int*3)(); ps=[]
    for i,k in enumerate('ABC'):
        q,h,a,t=g[k]; p,y=PT[k].at(q); D[i]=[*(p-O),y]; D[i,1]+=h; s[i]=ID[(a,int(round(t*4))%400)]
        d=abs((y-(g['yaw']+math.pi)+math.pi)%(2*math.pi)-math.pi); ps.append(PB[min(11,int(math.degrees(d)/15))])
    o=(ct.c_int*15)(); FL.eval2(E.ctypes.data_as(dp),g['yaw'],g['pit'],3,s,D.ctypes.data_as(dp),o,None); o=np.array(o).reshape(3,5)
    v=[]
    for i in range(3):
        k=.74; o[i,:4]=(o[i,:4]*k+.5).astype(int)
    for w,cw,px,cl,ce in o:
        tot=w*px//cw if cw else w*4; tot=max(tot,px); f=.2+.8*(min(cl,768)-4)/764 if cl>=4 else 0; v.append((f,min(1,cl/tot) if tot else 0,ce,cl))
    c=[i for i in range(3) if v[i][2]]
    if not c: return 0,0,o
    m=max(c,key=lambda i:v[i][3]); f,p,_,_=v[m]
    sc=2*(r10(1000*f*p)+ps[m])+sum(r10(1000*v[i][0]*v[i][1]) for i in range(3) if i!=m); so=2*(1000*f*p+ps[m])+sum(1000*v[i][0]*v[i][1] for i in range(3) if i!=m)
    if v[m][1]<.6: return 0,0,o
    return sc,so,o
