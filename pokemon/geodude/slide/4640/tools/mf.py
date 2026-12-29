# joint search: cart spot x turn phase of the slid Geodude x phase of the other x aim, real scorer
import sys; SD=int(sys.argv[1]); SEC=float(sys.argv[2]); OFF=eval(sys.argv[3]) if len(sys.argv)>3 else None
A_=sys.argv; sys.argv=['x','N2']; exec(open('/tmp/w/s7.py').read().split("if __name__=='__main__':")[0].replace("tags=sys.argv[1:]; ",""))
import time
T=[]
for i in (1,2,3,4): T+=pickle.load(open('/srv/bz/j/pt%d.p'%i,'rb'))
EE=[];BB=[];AA=[];base=slot0(T[45][2])
for d,t,ph in T:
    r=[ph[0x20+24*i:0x38+24*i] for i in range(12)]; v=struct.unpack('>3f',ph[8:20]); EE.append(v)
    for q in r:
        if struct.unpack('>I',q[:4])[0]>>19==74: (BB if struct.unpack('>f',q[16:20])[0]>-1000 else AA).append(q)
EE=np.array(EE); print(len(EE),len(AA),len(BB))
i0=[i for i in range(12) if struct.unpack('>I',base[0x20+24*i:0x24+24*i])[0]>>19==74]; iA=i0[1]
def mk(g):
    s=min(max(g[0],0),len(EE)-1.001); k=int(s); E=EE[k]*(1-(s-k))+EE[k+1]*(s-k); b=BB[int(min(max(round(g[1]),0),len(BB)-1))]; bx,by,bz=struct.unpack('>3f',b[8:20]); b=b[:8]+struct.pack('>3f',bx+g[5],by,bz+g[6])+b[20:]; a=AA[int(min(max(round(g[2]),0),len(AA)-1))]
    p=base[:0x20]+b+base[0x38:]; p=p[:0x20+24*iA]+a+p[0x38+24*iA:]; return aim(p,tuple(float(x) for x in E),g[3],g[4]),E
FX=eval(A_[4]); RD=1.; r=np.random.default_rng(SD); t0=time.time(); LO,HI=OFF; P=[(0,0,((LO+HI)/2,45,45,2.7954-.002*((LO+HI)/2-45),-.0021,*FX),None)]
def val(s): return s['score']+.001*s['clr'][1]+.0005*s['tot'][0]
while time.time()-t0<SEC:
    J=[];G=[]
    for _ in range(48):
        g=list(P[int(len(P)*r.random()**2)][2]); w=10**(-1.7*r.random())
        for k,sg in ((0,14),(1,8),(2,8),(3,.05),(4,.04),(5,RD*.5),(6,RD*.5)):
            if r.random()<.6: g[k]+=sg*w*r.normal()
        if r.random()<.3 : 
            ds=12*w*r.normal(); g[0]+=ds; g[3]-=.002*ds
        q_=math.hypot(g[5],g[6]); g[5:]=list(FX)
        g[0]=min(max(g[0],LO),HI)
        q,E=mk(g); J.append(q); G.append((tuple(g),tuple(round(float(x),1) for x in E)))
    for g,s in zip(G,prun(J)): P.append((val(s),s['score'],g[0],g[1],s['clr'][:2],s['tot'][:2]))
    P.sort(key=lambda x:-x[0]); Q=[];seen=set()
    for x in P:
        c=(round(x[2][0]/2),round(x[2][1]),round(x[2][2]/2))
        if sum(1 for z in Q if (round(z[2][0]/2),round(z[2][1]),round(z[2][2]/2))==c)<3: Q.append(x)
        if len(Q)>=40: break
    P=Q
for x in P[:6]: print(SD,x[1],[round(float(z),4) for z in x[2]],x[3:])
pickle.dump(P,open('/tmp/w/mf%s.p'%A_[1],'wb'))
