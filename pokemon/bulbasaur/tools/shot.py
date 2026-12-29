from G import *
sys.path[:0]=['/tmp/w/emu']; import oracle
def rec_view(P):
    f=struct.unpack('>6f',P[8:32]); E=np.array(f[:3]); d=np.array(f[3:])-E; d/=np.linalg.norm(d); return E,math.atan2(d[0],d[2]),math.asin(d[1])
def reaim(P,y,p):
    E,_,_=rec_view(P); d=20*np.array([math.cos(p)*math.sin(y),math.sin(p),math.cos(p)*math.cos(y)]); return oracle.setf(P,8,*E,*(E+d))
def recs(P): return [(struct.unpack('>I',P[0x20+24*i:0x24+24*i])[0]>>13&63,)+tuple(round(v,1) for v in struct.unpack('>5f',P[0x24+24*i:0x38+24*i])) for i in range(4)]
def tune(P,w=.05,rounds=3,n=2):
    _,y,p=rec_view(P); best=(0,)
    for r in range(rounds):
        A=[(y+w*i/4,p+w*.7*j/4) for i in range(-4,5) for j in range(-4,5)]; O=oracle.prun([reaim(P,*a) for a in A],n=n); k=max(range(len(A)),key=lambda i:(O[i]['score'],-abs(i-40)))
        if O[k]['score']>=best[0]: best=(O[k]['score'],A[k],O[k]['clr'][:3],O[k]['tot'][:3])
        y,p=best[1]; w*=.35
    return best
def shoot(g,tag,pat,Tz,yaw,pit,Tp,png=None,cap=64,pre=(0,0,0)):
    g.load(tag); i=0; cs=pat.split()
    for n_,c in enumerate(cs):
        if pre[2] and n_==len(cs)-1:
            g.step({'L':'C_Left','R':'C_Right'}[c]); ride(g,15-pre[2])
            for _ in range(pre[2]): g.step('',pre[0],pre[1])
        elif c in'LR': g.step({'L':'C_Left','R':'C_Right'}[c]); ride(g,15)
        else: ride(g,int(c))
    while g.T<Tz: g.step()
    Ts=g.T; px=py=0; k=0
    while g.T<Tp:
        _,y,p=view(g.e)
        if k<9: g.step('Z'); k+=1; continue
        ex=-wr(yaw-y)/.0003125; ey=(pit-p)/.0001875; x=max(-cap,min(cap,ex*.35)); v=max(-cap,min(cap,ey*.35)); x=max(px-9,min(px+9,x)); v=max(py-9,min(py+9,v)); px,py=x,v
        g.step('Z',int(x) if abs(x)>=7 else (int(math.copysign(7,ex)) if abs(ex)>5 else 0),int(v) if abs(v)>=7 else (int(math.copysign(7,ey)) if abs(ey)>5 else 0)); k+=1
    _,y,p=view(g.e); q=g.q(); g.step('Z A'); g.step('Z A')
    for i in range(6): g.step('Z')
    b=bytes(g.e.rd(0x800B0598,0x3a0))
    if png: g.e.shot(png)
    return b,(wr(yaw-y),pit-p),q,Ts,k
if __name__=='__main__':
    tag,i=sys.argv[1],sys.argv[2]; g=P('sh'+i)
    for job in eval(sys.argv[3]):
        pat,Tz,yaw,pit,Tps=job
        for Tp in Tps:
            b,er,q,Ts,k=shoot(g,tag,pat,Tz,yaw,pit,Tp,'/tmp/shot_%s_%s.png'%(tag,i)); O=oracle.prun([b],n=1)[0]; t=tune(b)
            print(tag,pat,'zoom',Ts,'Tp',Tp,'err %.4f %.4f q%.4f lat%.3f'%(*er,*q),recs(b)[:3],'game score',O['score'],'tuned',t[0],np.round(t[1],4),t[2:],'view',np.round(rec_view(b)[1:],4),flush=True)
            pickle.dump((job,Tp,g.inp,b,t),open('sh_%s_%s_%d.p'%(tag,i,Tp),'wb'))
    g.e.close()
