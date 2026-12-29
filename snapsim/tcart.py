from cart import *; from recp import *; import sys
def err(q,r):
    pos=struct.unpack('>3f',r['mv'][12:24]); d=lambda a,b:max(abs(a[j]-b[j]) for j in range(3))
    y=(q.yaw+q.dir-r['yaw']-r['dir']+3.14159265)%6.2831853-3.14159265
    return [abs(q.m-r['moveTime'])+(q.blk!=r['blk']),abs(q.cp-r['cp']),abs(y),abs(q.pitch-r['pitch']),d(q.pos,pos),abs(q.rx-r['rx']),abs(q.ry-r['ry']),abs(q.tsm-r['tsm']),d(q.eye,r['eye']),d(q.at,r['at']),d(q.tgt,r['tgt']),abs(q.mul-struct.unpack('>f',r['mv'][0x28:0x2c])[0])]
TOL=[1e-4,1e-4,3e-4,3e-4,.02,.1,.1,1e-5,.05,.05,1.5,1e-6]
def cp(q): z=St(); C.memmove(C.byref(z),C.byref(q),C.sizeof(St)); return z
def bobtab(am,sp,N=20000):
    z=St(); z.vamp=am; z.vspd=sp; V_=[];P_=[]
    for _ in range(N): L.bob(C.byref(z),1); V_.append(z.vib); P_.append(z.vibph)
    return np.array(V_),np.array(P_)
def bobset(q,tab,v0,v1):      # step whose bobbing is v1 and the one before v0
    e=abs(tab[0][1:]-v1)+abs(tab[0][:-1]-v0); i=int(np.argmin(e))+1; q.vib=float(tab[0][i]); q.vibph=float(tab[1][i])
G=[(0,1,4,11),(2,3,5,6,7),(8,9),(10,)]
def grp(z,r):
    e=np.array(err(z,r)); return e,[all(e[k]<=TOL[k] for k in g) for g in G]
def test(n,verb=2):
    co=Course(open(f'/srv/bz/w/rec_{n}/o.start.ram','rb').read()); q=co.start(); go=False; cnt=dict(clean=0,split=0,lost=0,resync=0); mx=np.zeros(12); pi=(0,0,0); torn=0; vp=0; bad=0; sp0=0; g0=q.t; per={}; last=None
    for f,d in frames(n):
        r=parse(d); v=struct.unpack('>f',r['pl'][0x58:0x5c])[0]; i=(r['cur'],r['ix'],r['iy']); st=struct.unpack('>i',r['pl'][0x64:0x68])[0]
        if not go:
            if r['moveTime']>0: go=True; am,sp=struct.unpack('>2f',r['pl'][0x5c:0x64]); vn=v
            else: vp=v; pi=i; continue
            if n[:3] in('riv','cav','val'): q.vamp=am; q.vspd=sp; tab=bobtab(am,sp); i_=int(np.argmin(abs(tab[0][1:]-vn)+abs(tab[0][:-1]-vp))); q.vib=float(tab[0][i_]); q.vibph=float(tab[1][i_])
        best=None
        for ii in dict.fromkeys([i,pi]):
            for ss in dict.fromkeys([sp0,st]):
                c=[q]; 
                for _ in range(6): z=cp(c[-1]); z.stop=ss; co.step(z,*ii); c.append(z)
                e=[grp(z,r) for z in c]; w=[[k for k in range(7) if e[k][1][g]] for g in range(4)]
                if all(w):
                    full=[k for k in (1,2,0,3,4,5,6) if all(e[k][1])]
                    if full: best=(0,c[full[0]],e[full[0]][0]); break
                    lo=min(min(x) for x in w); best=best or (1,c[lo],None)
                elif best is None and not torn: first=(f,i,cp(q),e)
            if best and best[0]==0: break
        if best:
            q=best[1]; torn=0
            if best[0]==0: cnt['clean']+=1; mx=np.maximum(mx,best[2])
            else: cnt['split']+=1
        else:
            torn+=1; cnt['lost']+=1
            pp=struct.unpack('>3f',r['mv'][12:24])
            if torn>=2 and pp[0]==r['eye'][0] and pp[2]==r['eye'][2] or torn>40:
                f0,i0,q0,e0=first; bad+=1
                if bad<=verb:
                    print(n,'LOST at frame',f0,'cur %x'%i0[0],i0[1:],'di',q0.di,'turn',q0.turn,'zoom',q0.zoom,q0.zi,'thr',q0.thr,'blk',q0.blk,'m',round(q0.m,4))
                    for k in range(3): print('   ',k,e0[k][0].round(4).tolist())
                p=struct.unpack('>3f',r['mv'][12:24])
                while q.blk<r['blk'] and L.move(co.c,C.byref(q))==0: pass
                if q.blk!=r['blk']: print(n,'cannot follow block',q.blk,r['blk']); break
                q.m=r['moveTime'];q.cp=r['cp'];q.mul,=struct.unpack('>f',r['mv'][0x28:0x2c]);q.spd,=struct.unpack('>f',r['mv'][0x24:0x28]);q.pitch=r['pitch'];q.yaw=r['yaw'];q.dir=r['dir'];q.rx=r['rx'];q.ry=r['ry'];q.ax=r['ax'];q.ay=r['ay'];q.tsm=r['tsm'];q.sx=r['sx'];q.vib=v; q.turn=0
                if q.vamp and v!=v0: bobset(q,tab,v0,v)
                zz=bool(i[0]&0x2000); q.zoom=2 if zz else 0; q.zi=10; q.tdz=0
                if zz: q.di=-1
                else: q.di=int(np.argmin([abs(x-r['dir']) for x in (-np.pi,-np.pi/2,0,np.pi/2)]))
                for a in range(3): q.pos[a]=p[a];q.eye[a]=r['eye'][a];q.at[a]=r['at'][a];q.pp[a]=p[a];q.ce[a]=q.eye[a];q.ca[a]=q.at[a];q.tgt[a]=r['tgt'][a]
                torn=0; cnt['resync']+=1
        pi=i; sp0=st; v0=v
    print('==',n,'steps',q.t,cnt,'frame',f,'blk',q.blk,round(q.m,3),'max',mx.round(5).tolist())
if __name__=="__main__":
  for n in sys.argv[1:]: test(n)
