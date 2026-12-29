import ctypes as C,struct,sys,math
L=C.CDLL('./path.so'); L.uni.restype=C.c_float; L.uni.argtypes=[C.c_uint32,C.c_float,C.c_int]; L.evalp.argtypes=[C.c_uint32,C.c_float,C.c_int,C.POINTER(C.c_float)]
L.interr=C.c_int.in_dll(L,'ERR')
def f32(x): return struct.unpack('f',struct.pack('f',x))[0]
def spd(x,c): return math.sqrt(max(0,c[0]*x**4+c[1]*x**3+c[2]*x*x+c[3]*x+c[4]))
def integ(s,e,c):
    st=(e-s)/8; return (spd(s,c)+sum((4 if i%2==0 else 2)*spd(s+st*(i-1),c) for i in range(2,9))+spd(e,c))*st/3
for nm in sys.argv[1:]:
    b=open(f'/srv/bz/w/ram_{nm}.bin','rb').read(); buf=C.create_string_buffer(b,len(b)); L.setram(buf)
    W=lambda a:struct.unpack('>I',b[a&0x3fffff:(a&0x3fffff)+4])[0]; F=lambda a:struct.unpack('>f',b[a&0x3fffff:(a&0x3fffff)+4])[0]
    p=W(0x80366BA4+8)
    while W(p+8)>>24==0x80: p=W(p+8)
    while p>>24==0x80:
        g=W(W(p+4)); ma=W(g+0x18); D=[F(W(p+4)+4+4*i) for i in range(3)]
        for j in (1,2):
            q=W(ma+4*j); d=W(q+4); n=W(d)&0xffff; pp=W(d+0x10); sf=W(d+0x14); dur=F(d+0xc); res=[]
            for s in range(n-1):
                c=[F(sf+20*s+4*i) for i in range(5)]; tot=(F(pp+4*s+4)-F(pp+4*s))*dur
                # bad targets at dyadic interval [lo,hi]: base=arc(lo), bad tt = 2*I(lo,mid)
                def rec(lo,hi,base,lv):
                    m=(lo+hi)/2; i1=integ(lo,m,c); t=base+2*i1
                    par=(t)/dur+F(pp+4*s)
                    if par<1 and t<tot:
                        o=(C.c_float*3)(); o2=(C.c_float*3)()
                        # exact true position via tiny offset
                        L.evalp(d,f32(par+3e-5),1,o2); L.evalp(d,f32(par-3e-5),1,o)
                        T=[(o[k]+o2[k])/2 for k in range(3)]
                        # wrong position: uniform param = (s+m)/(n-1)
                        t2=m; q1=1-t2; w=[q1**3/6,(3*t2**3-6*t2*t2+4)/6,(3*(t2*t2-t2**3+t2)+1)/6,t2**3/6]; pt=W(d+8)
                        X=[sum(w[a]*F(pt+12*(s+a)+4*k) for a in range(4)) for k in range(3)]
                        J=[(X[k]-T[k]) for k in range(3)]
                        if any(v!=v or abs(v)>1e6 for v in J+T): J=T=[0,0,0]
                        res.append((math.dist(J,(0,0,0)),lv,s,par,[round(v) for v in J],[round(v) for v in T]))
                    if lv<4: rec(lo,m,base,lv+1); rec(m,hi,base+i1,lv+1)
                rec(0,1,0,1)
            res.sort(reverse=True)
            print(nm,W(p),'joint',j,'len',round(dur*100))
            for r in sorted([r for r in res if r[0]>8],key=lambda r:r[3]):print('    err',round(r[0],1),'lv',r[1],'seg',r[2],'par',round(r[3],6),'jump',r[4],'at',r[5])
        p=W(p+0xc)
