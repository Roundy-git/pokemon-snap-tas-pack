import numpy as np, struct
def walk(r,start,stop_cnt=200000):
    """r: big-endian u32 array of RDRAM. yields dict events: ('dl',addr) and ('tri',v0,v1,v2 clip-less world coords)"""
    seg=[0]*16; seg[0]=0; P=np.eye(4); M=[np.eye(4)]; V=np.zeros((64,4)); out=[]; stack=[]; pc=start; geo=0
    b=r.astype('>u4').tobytes()
    def ad(a):
        return ((seg[(a>>24)&15]+(a&0xffffff))&0x7fffff) if a<0x80000000 else a&0x7fffff
    def mtx(a):
        a=ad(a); d=np.frombuffer(b[a:a+64],'>u2').astype(np.int64).reshape(2,16); i=d[0]; i=np.where(i>32767,i-65536,i); return (i+d[1]/65536.).reshape(4,4)
    n=0
    while n<stop_cnt:
        n+=1; w0,w1=struct.unpack_from('>II',b,pc); pc+=8; op=w0>>24
        if op==0xDF:
            if not stack: break
            pc=stack.pop()
        elif op==0xDE:
            t=ad(w1); out.append(('dl',w1))
            if (w0>>16)&0xff==0: stack.append(pc)
            pc=t
        elif op==0xDB:
            if (w0>>16)&0xff==6: seg[(w0&0xffff)//4]=w1&0x7fffff; out.append(('seg',(w0&0xffff)//4,w1))
        elif op==0xDA:
            f=(w0&0xff)^1; m=mtx(w1)
            if f&4: P=m if f&2 else m@P
            else:
                if f&1: M.append(M[-1].copy())
                M[-1]=m if f&2 else m@M[-1]
        elif op==0xD8:
            for _ in range(w1//64):
                if len(M)>1: M.pop()
        elif op==0x01:
            c=(w0>>12)&0xff; e=(w0&0xff)>>1; a=ad(w1)
            for i in range(c):
                x,y,z=struct.unpack_from('>3h',b,a+16*i); V[e-c+i]=np.array([x,y,z,1.])@M[-1]
        elif op in(5,6):
            for w in ((w0,) if op==5 else (w0,w1)):
                i,j,k=[((w>>s)&0xff)//2 for s in(16,8,0)]; out.append(('tri',V[i].copy(),V[j].copy(),V[k].copy(),geo))
        elif op==0xD9: geo=(geo&(w0&0xffffff))|w1
        elif op==0xFF: out.append(('cimg',w1))
        elif op==0xFE: out.append(('zimg',w1))
        elif op in(0x02,0x03,0x07): out.append(('other',hex(w0)))
        elif op==0xE2: out.append(('rm',w1))
    return out,P
def groups(out):
    """split into list of (key,tris) by z image; terrain first, then each pokemon"""
    g=[];cur=None
    for o in out:
        if o[0]=='zimg': cur=[o[1],[]]; g.append(cur)
        elif o[0]=='tri' and cur is not None: cur[1].append(o[1:])
    return g
