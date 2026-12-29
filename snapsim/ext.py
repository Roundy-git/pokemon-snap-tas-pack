"""RAM dump with a photo scoring list -> arrays the rasterizer takes.
groups: ('C'|'A', index) runs of triangles in draw order; 'copy' marks Z->before copies"""
import numpy as np,struct
from tex import Tmem,alphafn
from dlwalk import ops,start,mtx
def mulm(a,b):   # RSP 16.16 matrix product, low partial products truncated one by one
    al=a&0xffff; ah=a>>16; bl=b&0xffff; bh=b>>16; r=np.zeros((4,4),np.int64)
    for i in range(4):
        for j in range(4):
            s=0
            for k in range(4): s+=((int(al[i,k])*int(bl[k,j]))>>16)+int(al[i,k])*int(bh[k,j])+int(ah[i,k])*int(bl[k,j])+((int(ah[i,k])*int(bh[k,j]))<<16)
            r[i,j]=s
    return r
ID=np.eye(4,dtype=np.int64)*65536
def extract(b,st=None):
    M=[ID]; stk=[]; mv=ID; P=ID; mats=[]; mk={}
    verts=[]; vb=[0]*64; tris=[]; groups=[]; zimg=0xc000000; ol=oh=gm=0; tex=None; tlut=0; other={}
    tile={}; timg=None; cc=None; prim=env=blendc=0; texs=[]; tkey={}; ncopy=0; scale=(0xffff,0xffff); ton=0
    def matid():
        k=mv.tobytes()
        if k not in mk: mk[k]=len(mats); mats.append(mv.copy())
        return mk[k]
    cur=None; info=[]
    seg={}; zad=[]; T=Tmem(); tk={}; TX=[]
    for op,w0,w1,a,d in ops(b,start(b) if st is None else st):
        if op==0xdb and (w0>>16)&255==6: seg[(w0&0xffff)//4]=w1&0x7fffff
        if op==0xda:
            p=(w0&255)^1; m=mtx(b,a)
            if p&4: P=m if p&2 else mulm(m,P)
            else:
                if p&1: stk.append(mv)
                mv=m if p&2 else mulm(m,mv)
        elif op==0xd8:
            for _ in range(w1//64): mv=stk.pop() if stk else mv
        elif op==1:
            n=(w0>>12)&255; e=(w0&255)>>1; i=matid(); r=np.frombuffer(b[a:a+16*n],'>i2').reshape(n,8); al=np.frombuffer(b[a:a+16*n],'u1').reshape(n,16)[:,15]
            for k in range(n): vb[e-n+k]=len(verts); verts.append((i,int(r[k,0]),int(r[k,1]),int(r[k,2]),int(r[k,4]),int(r[k,5]),int(al[k])))
        elif op in(5,6,7):
            if cur!=zimg or not groups or groups[-1][0]!=(zimg>>24): groups.append([zimg>>24,len(tris),0]); cur=zimg
            t=[(w0>>16)&255,(w0>>8)&255,w0&255]; L=[t]
            if op!=5: L.append([(w1>>16)&255,(w1>>8)&255,w1&255])
            two=(oh>>20)&3==1; need=(ol&0x1000 or (ol&3==1 and blendc&255)) and cc; key=(ol,oh&0x30c000,gm,cc,prim&255,env&255,blendc,ton,scale)+((T.ver,tuple((k,tuple(v)) for k,v in tile.items())) if need else ())
            if key not in tkey:
                tkey[key]=len(info); ti=-1; f=(1.,0.,0.,0.)
                if need:
                    f=alphafn(cc,two,prim,env)
                    if (f[1] or f[3]) and ton&2:
                        q=T.alpha(tile.get((ton>>0)&0,tile.get(0,[0,0,0,0])),(oh>>14)&3); q['us']*=scale[0]/65536; q['ut']*=scale[1]/65536
                        if q['al'].min()==255: f=(f[0]+f[1],0.,f[2]+f[3],0.)
                        else: ti=len(TX); TX.append(q)
                info.append(dict(ol=ol,oh=oh,gm=gm,cc=cc,ton=ton,prim=prim,env=env,blendc=blendc,scale=scale,tex=ti,f=f))
            for t in L: tris.append((vb[t[0]//2],vb[t[1]//2],vb[t[2]//2],tkey[key])); groups[-1][2]=len(tris)
        elif op in(0xe2,0xe3):
            n=(w0&255)+1; sh=32-((w0>>8)&255)-n; m=((1<<n)-1)<<sh
            if op==0xe2: ol=(ol&~m)|w1
            else: oh=(oh&~m)|w1
        elif op==0xd9: gm=(gm&(w0&0xffffff))|w1
        elif op==0xd7: ton=w0&255; scale=(w1>>16,w1&0xffff)
        elif op==0xfe:
            zimg=w1
            if w1>>24==10: zad.append((seg[10],seg[11]))
            groups.append([zimg>>24,len(tris),len(tris)]); cur=zimg
        elif op==0xfc: cc=(w0&0xffffff,w1)
        elif op==0xfa: prim=w1
        elif op==0xfb: env=w1
        elif op==0xf9: blendc=w1
        elif op==0xfd: timg=(a,(w0>>19)&3,(w0&0xfff)+1,w1)
        elif op==0xf5: t=(w1>>24)&7; tile.setdefault(t,[0,0,0,0]); tile[t][0]=w0&0xffffff; tile[t][1]=w1
        elif op==0xf2: t=(w1>>24)&7; tile.setdefault(t,[0,0,0,0]); tile[t][2]=w0&0xffffff; tile[t][3]=w1&0xffffff
        elif op==0xf3: T.block(b,timg,w0,w1,tile.get((w1>>24)&7,[0,0]))
        elif op==0xf4: T.tile(b,timg,w0,w1,tile.get((w1>>24)&7,[0,0]))
        elif op==0xf0: T.tlut(b,timg,w0,w1,tile.get((w1>>24)&7,[0,0]))
    gs=[g for g in groups if g[2]>g[1] or g[0]==10]
    return dict(P=P,mats=np.array(mats,np.int32).reshape(-1,16),verts=np.array(verts,np.int32).reshape(-1,7),tris=np.array(tris,np.int32).reshape(-1,4),info=info,alpha=TX,groups=gs,zc=seg.get(12),zad=zad)
if __name__=='__main__':
    import sys,time
    for f in sys.argv[1:]:
        t=time.time(); s=extract(open(f,'rb').read()); print(f,s['mats'].shape,s['verts'].shape,s['tris'].shape,len(s['info']),s['groups'],round(time.time()-t,2)); print((s['P']/65536).round(4).tolist())
