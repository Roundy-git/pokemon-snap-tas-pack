"""walk the scoring display list of a RAM dump -> matrices, vertices, triangles in draw order"""
import numpy as np,struct
def ops(b,pc,lim=400000):
    seg=[0]*16; st=[]; pc0=pc; first=True
    while lim:
        if pc==pc0 and not first: return
        first=False; lim-=1; w0,w1=struct.unpack_from('>II',b,pc); pc+=8; op=w0>>24; a=((seg[(w1>>24)&15]+(w1&0xffffff))&0x7fffff) if w1<0x80000000 else w1&0x7fffff; yield op,w0,w1,a,len(st)
        if op==0xdf:
            if not st: return
            pc=st.pop()
        elif op==0xde:
            if (w0>>16)&255==0: st.append(pc)
            pc=a
        elif op==0xdb and (w0>>16)&255==6: seg[(w0&0xffff)//4]=w1&0x7fffff
def start(b):
    r=np.frombuffer(b,'>u4'); i=np.where(r==0x800ae8f8)[0]; assert len(i),'no score list'; return 4*int(i[0])-4-0x18
def mtx(b,a):
    d=np.frombuffer(b[a:a+64],'>u2').astype(np.int64).reshape(2,16); v=(d[0]<<16)|d[1]; return np.where(v>>31,v-(1<<32),v).reshape(4,4)
if __name__=='__main__':
    import sys,collections
    for f in sys.argv[1:]:
        b=open(f,'rb').read(); c=collections.Counter(); g=collections.Counter(); ol=0; oh=0; gm=0; P=[]; nm=0; comb=0; tex=0; cl=collections.Counter()
        for op,w0,w1,a,d in ops(b,start(b)):
            cl[op]+=1
            if op in(0xe2,0xe3):
                n=(w0&255)+1; sh=32-((w0>>8)&255)-n; m=((1<<n)-1)<<sh
                if op==0xe2: ol=(ol&~m)|w1
                else: oh=(oh&~m)|w1
            elif op==0xd9: gm=(gm&(w0&0xffffff))|w1
            elif op==0xda:
                p=(w0&255)^1
                if p&4: P.append((p,mtx(b,a)))
                nm+=1; g[p]+=1
            elif op==0xd7: tex=w0&255
            elif op in(5,6): c[(hex(ol),hex((oh>>20)&3),hex(gm),tex)]+=1+(op==6)
        print(f,{hex(k):v for k,v in cl.items()}); print(dict(g))
        for k,v in c.most_common(): print('  ',k,v)
        for p,m in P: print(p,(m/65536).round(5).tolist())
