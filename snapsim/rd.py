import ctypes as C,numpy as np
from ext import extract
L=C.CDLL(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/rdp.so')
class Mode(C.Structure): _fields_=[('flags',C.c_int),('zmode',C.c_int),('tex',C.c_int),('alpha',C.c_float),('f',C.c_float*4)]
class Tex(C.Structure): _fields_=[('al',C.c_void_p)]+[(k,C.c_int) for k in 'w h cs ct ms mt ss st'.split()]+[('us',C.c_float),('ut',C.c_float),('uls',C.c_int),('ult',C.c_int)]
def texs(al):
    T=(Tex*max(1,len(al)))()
    for t,a in zip(T,al):
        for k,v in a.items(): setattr(t,k,v.ctypes.data if k=='al' else v)
    return T
ZT=np.dtype([('z','u2',3072),('hz','u1',3072)])
def modes(info,tm=None):
    M=(Mode*max(1,len(info)))()
    for m,i in zip(M,info):
        ol,gm=i['ol'],i['gm']; f=0
        if gm&0x400:f|=1
        if gm&0x200:f|=2
        if ol&0x10:f|=4
        if ol&0x20:f|=8
        if ol&0x1000:f|=16
        if ol&8:f|=32
        if ol&3==1 and i['blendc']&255:f|=64
        if ol&0x300==0x100:f|=128
        m.flags=f; m.zmode=(ol>>10)&3; m.tex=i.get('tex',-1); m.alpha=i['blendc']&255; m.f[:]=i['f']
    return M
p=lambda a:a.ctypes.data_as(C.c_void_p)
def newz():
    z=np.zeros(1,ZT); z['z']=0xfffc; return z
def cp(z):   # game copies Z with 16-bit texrects: hidden bits follow bit 0
    return z['z'].reshape(48,64).copy()
def run(s):
    M=modes(s['info']); tx=texs(s['alpha']); Z={12:newz(),10:newz()}; cv=np.full(3072,7,np.uint8); own=[];bef=[]
    P=np.asarray(s['P'],np.int32).ravel(); v=np.ascontiguousarray(s['verts']);t=np.ascontiguousarray(s['tris']); m=np.ascontiguousarray(s['mats'])
    for g,a,b in s['groups']:
        if g==10: Z[10]=newz(); bef.append(cp(Z[12]))
        L.drawv(p(m),len(m),p(P),p(v),len(v),p(t),a,b,M,tx,p(Z[g]),p(cv))
        if g==10: own.append(cp(Z[10]))
        if g==12 and not own: ter=cp(Z[12])
    return cp(Z[12]),own,bef,ter
def truth(b,s):
    g=lambda a:np.frombuffer(b[a:a+6144],'>u2').reshape(48,64).astype(np.uint16)
    return g(s['zc']),[g(a) for a,_ in s['zad']],[g(c) for _,c in s['zad']]
def rep(i,s,b,verb=1,**k):
    f,own,bef,ter=run(s,**k); F,O,B=truth(b,s); out=[f'final {(F!=f).sum()}/{(F!=0xfffc).sum()}']; bad=0; n=0
    for k in range(len(own)):
        A=O[k]!=0xfffc;Q=own[k]!=0xfffc; bad+=(A!=Q).sum(); n+=A.sum(); out.append(f'own{k} px {A.sum()}/{Q.sum()} dif {(A!=Q).sum()} zdif {(O[k]!=own[k])[A&Q].sum()} bef {(B[k]!=bef[k]).sum()}')
    if verb: print(i,' | '.join(out))
    return bad,n,(F!=f).sum()
if __name__=='__main__':
    import sys
    S=[(open(f'/srv/bz/w/gr1/{i}.ram','rb').read()) for i in range(5)]; S=[(extract(b),b) for b in S]
    for r in range(3):
      for off in (0,.5):
        L.setopt(r,C.c_double(off),C.c_double(off)); print('round',r,off,[tuple(map(int,rep(i,s,b,r==0 and off==0))) for i,(s,b) in enumerate(S)])
