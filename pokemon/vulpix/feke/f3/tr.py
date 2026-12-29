from aimz import *
W=W3(); q=open('/tmp/c1.wb','rb').read(); C.memmove(C.byref(W),q,C.sizeof(W))
def an(z): return angles(z.c.eye[:],z.c.at[:])
for name,S in dict(look80=[(0,80,0)]*40,look60=[(0,60,0)]*40,zoom80=[(0x2000,0,0)]*11+[(0x2000,80,0)]*30,zoomstick=[(0x2000,80,0)]*40,both=[(0,80,0)]*15+[(0x2000,80,0)]*30,downz=[(0x2000,0,0)]*11+[(0x2000,0,-80)]*30, R80=[(0x10,80,0)]*30).items():
    z=cpw(W); a=an(z); o=[]
    for u in S: wstep(z,*u); b=an(z); o.append((round((b[0]-a[0]+math.pi)%(2*math.pi)-math.pi,3),round(b[1]-a[1],3)))
    print(name,[ (k+1,x) for k,x in enumerate(o) if k%4==3])
o=pickle.load(open('/tmp/c1_a.p','rb')); print('bt',o[2]); z=cpw(W); print('view',an(z)); run(z,[(0,43,0,0)]); print('target',shot(z)[:3])
