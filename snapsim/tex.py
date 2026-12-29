"""texture memory of the N64 (4 KB) and decoding of a tile's alpha channel"""
import numpy as np
def f12(x): return x/4.
class Tmem:
    def __init__(s): s.m=bytearray(4096); s.ver=0
    def block(s,b,timg,w0,w1,tile):
        a,siz,wd,_=timg; uls=(w0>>12)&0xfff; ult=w0&0xfff; lrs=(w1>>12)&0xfff; dxt=w1&0xfff; t=(tile[0]&0x1ff)*8
        n=((lrs-uls+1)<<siz)>>1; n=(n+7)&~7; a+=((uls<<siz)>>1)+ult*((wd<<siz)>>1); acc=0; n=min(n,4096)
        for i in range(0,n,8):
            q=b[a+i:a+i+8]; q=q+bytes(8-len(q))
            if (acc>>11)&1: q=q[4:]+q[:4]
            o=(t+i)&4095; s.m[o:o+8]=q; acc+=dxt
        s.ver+=1
    def tile(s,b,timg,w0,w1,tile):
        a,siz,wd,_=timg; uls=((w0>>12)&0xfff)>>2; ult=(w0&0xfff)>>2; lrs=((w1>>12)&0xfff)>>2; lrt=(w1&0xfff)>>2; t=(tile[0]&0x1ff)*8; ln=((tile[0]>>9)&0x1ff)*8
        for j in range(ult,lrt+1):
            src=a+((j*wd+uls)<<siz>>1); n=(((lrs-uls+1)<<siz>>1)+7)&~7
            for i in range(0,n,8):
                q=b[src+i:src+i+8]; q=q+bytes(8-len(q))
                if (j-ult)&1: q=q[4:]+q[:4]
                o=(t+(j-ult)*ln+i)&4095; s.m[o:o+8]=q
        s.ver+=1
    def tlut(s,b,timg,w0,w1,tile):
        a=timg[0]; u0=((w0>>12)&0xfff)>>2; u1=((w1>>12)&0xfff)>>2; t=(tile[0]&0x1ff)*8
        for i in range(u1-u0+1):
            o=(t+8*i)&4095; s.m[o:o+8]=b[a+2*(u0+i):a+2*(u0+i)+2]*4
        s.ver+=1
    def alpha(s,tile,tt):
        w0,w1,z0,z1=tile; fmt=(w0>>21)&7; siz=(w0>>19)&3; ln=((w0>>9)&0x1ff)*8; tm=(w0&0x1ff)*8; pal=(w1>>20)&15; mt=(w1>>14)&15; ms=(w1>>4)&15; ct=(w1>>18)&3; cs=(w1>>8)&3
        W=((z1>>12)-(z0>>12)>>2)+1; H=((z1&0xfff)-(z0&0xfff)>>2)+1
        W=(1<<ms) if ms else W; H=(1<<mt) if mt else H; W=max(1,min(W,1024)); H=max(1,min(H,1024))
        x=np.arange(W)[None,:]; y=np.arange(H)[:,None]; M=np.frombuffer(bytes(s.m),'u1'); off=tm+y*ln+((x<<siz)>>1); off=(off^(4*(y&1)))&4095; v=M[off].astype(int)
        if siz==0: v=np.where(x&1,v&15,v>>4)
        if siz>=2: lo=M[(off+1)&4095].astype(int)
        if tt and siz<2:
            i=v+(pal*16 if siz==0 else 0); e=0x800+i*8; h=M[e&4095].astype(int); l=M[(e+1)&4095].astype(int); al=(l&1)*255 if tt==2 else l
        elif fmt==0: al=(lo&1)*255 if siz==2 else M[(off+3)&4095].astype(int)
        elif fmt==3: al=(v&1)*255 if siz==0 else (v&15)*17 if siz==1 else lo
        elif fmt==4: al=v*17 if siz==0 else v
        else: al=np.full_like(v+x+y,255)
        al=np.broadcast_to(al,(H,W)).astype(np.uint8).copy()
        sh=lambda q:(1./(1<<q)) if q<11 else float(1<<(16-q))
        return dict(al=al,w=W,h=H,cs=cs,ct=ct,ms=ms,mt=mt,ss=((z1>>12)-(z0>>12))>>2,st=((z1&0xfff)-(z0&0xfff))>>2,us=sh(w1&15),ut=sh((w1>>10)&15),uls=z0>>12,ult=z0&0xfff)
def alphafn(cc,two,prim,env):
    """alpha = c0+c1*t+c2*sh+c3*t*sh from the combiner words"""
    w0,w1=cc; A=[((w0>>12)&7,(w1>>12)&7,(w0>>9)&7,(w1>>9)&7),((w1>>21)&7,(w1>>3)&7,(w1>>18)&7,w1&7)]
    P=(prim&255)/255.;E=(env&255)/255.
    def ev(t,sh):
        c=0.
        for k in ((0,1) if two else (1,)):
            f=[c,t,t,P,sh,E,1.,0.]; g=[0.,t,t,P,sh,E,0.,0.]; a,b,m,d=A[k]; c=(f[a]-f[b])*g[m]+f[d]; c=min(1,max(0,c))
        return c
    z=ev(0,0);t=ev(1,0);s=ev(0,1);b=ev(1,1); return z,t-z,s-z,b-t-s+z
