from rd import *; from m import *
# ride to zoom, save, aim, shoot. args tag c K Ta d ; Aticks...
def bell(tot,n):
    w=[math.sin(math.pi*(i+.5)/n)**2 for i in range(n)]; s=sum(w); o=[];acc=0;done=0
    for v in w: acc+=tot*v/s; k=round(acc)-done; 
    # integer with deadzone 7: distribute
    acc=0;done=0
    for v in w:
        acc+=tot*v/s; k=round(acc-done)
        if abs(k)<8: k=0
        o.append(k); done+=k
    r=round(tot-done); i=n//2
    while r:
        a=max(-3,min(3,r)); o[i]+=a; r-=a; i=(i+1)%n if abs(o[(i+1)%n])>=8 else n//2
    return o
PH=0x800B0598
def getp(e): return e.rd(PH,8*0x3a0)
def info(p):
    q=struct.unpack('>6f',p[8:0x20]); d=[q[i+3]-q[i] for i in range(3)]; pk=[(w>>19,(w>>13)&63,w&255)+struct.unpack('>5f',p[0x24+24*i:0x38+24*i]) for i in range(4) for w in struct.unpack('>I',p[0x20+24*i:0x24+24*i])]
    return q[:3],math.atan2(d[0],d[2]),math.asin(max(-1,min(1,d[1]/20))),[(a[0],a[1],a[2],round(a[3],2)) for a in pk if a[0]!=8191]
def base(e,Ta,d,c,K,dst,TZ=7290):
    e.load('/srv/bz/w/j6480.State'); e.c={}; e.log=[]
    ev=[(6500,'C_Down'),(6560,'C_Down'),(K,'C_Down'),(c,'C_Left'),(c+16,'C_Left'),(Ta,'C_Left'),(Ta+d,'C_Right')]
    ride(e,ev,TZ+40,Z=TZ,jl=0); e.save(dst); return list(e.log)
def shoot(e,src,xs,ys,kA,extra=14):
    e.load(src); e.c={}; p0=getp(e); e.log=[]
    for i in range(kA+extra): e.step('Z A' if kA<=i<kA+3 else 'Z',xs[i] if i<len(xs) else 0,ys[i] if i<len(ys) else 0)
    p=getp(e); ch=[i for i in range(8) if p[i*0x3a0:(i+1)*0x3a0]!=p0[i*0x3a0:(i+1)*0x3a0]]
    return p[ch[-1]*0x3a0:(ch[-1]+1)*0x3a0] if ch else None
if __name__=='__main__':
    tag=sys.argv[1]; c,K,Ta,d=map(int,sys.argv[2].split(':')); e=Biz(tag,secs=112); s='/srv/bz/w/z%s.State'%sys.argv[2].replace(':','_'); pre=base(e,Ta,d,c,K,s); pickle.dump(pre,open(s+'.p','wb')); S=st(e); print(S,view(S))
    xs=bell(-197,150); ys=bell(-2629,150); print(max(map(abs,xs)),max(map(abs,ys)),sum(xs),sum(ys))
    for kA in map(int,sys.argv[3].split(',')):
        p=shoot(e,s,xs,ys,kA)
        if p: E,y,pi,k=info(p); print(tag,kA,[round(v,2) for v in E],round(y,4),round(pi,4),k,'T end',e.w(0x80040CF4),flush=True); open('/srv/bz/j/%s_%d.ph'%(tag,kA),'wb').write(p)
        else: print(kA,'none')
    e.close()
