from take2 import *
W=W3(); q=open('/tmp/L1_s5.wb','rb').read(); C.memmove(C.byref(W),q,C.sizeof(W)); g=G('dbg')
for n in (26,27,25):
    g.load('L1_s5'); L,_=lst(W,[(0,n,30,-40,32768,0,0)],[(0,0,0)]*8); ch=[k for k in range(1,len(L)) if L[k]!=L[k-1]]; ZE,i,note=feed(g,W,L,'dbg'); print(n,ch,i,len(L),note)
def raw(seq):
    g.load('L1_s5'); z0=g.z.t; o=[]
    for u in seq:
        n_=g.step(bn(u[0]),u[1],u[2]); o.append((n_,round(g.last,2),g.z.rx,g.z.ry,round(g.z.sx,2)))
    return o
for a in (14,15,16,17,18,19,20): print(a,raw([(0,0,0)]*a+[(0,30,-40)]*10)[12:])
g.e.close()
