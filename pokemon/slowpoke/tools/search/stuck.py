from gm import *
BAD={0x337fb2,0x7f6633,0x007F66,0x00FF00,0x4CCCCC,0x7F667F,0xFF0000,0xFF4C19,0xFF7FB2}
bad=lambda x,z:(lambda r:r is None or r[1] in BAD)(ground(x,z))
def walk(p,t,R=67.5,v=3.3,stop=0):
    x,z=p
    for _ in range(2000):
        dx,dz=t[0]-x,t[1]-z; D=math.hypot(dx,dz)
        if D<max(v,stop): return (x,z),True
        ux,uz=dx/D,dz/D
        if bad(x+ux*v,z+uz*v) or bad(x+ux*R,z+uz*R): return (x,z),False
        x+=ux*v; z+=uz*v
E1=(4778.3,-3833.9);E2=(5479.7,-1544.5)
if __name__=='__main__':
    print('shore x at z:',[(z,next((x for x in range(5300,5800) if not bad(x,z)),None)) for z in range(-2700,-1000,100)],[(z,next((x for x in range(5300,5800) if not bad(x,z)),None)) for z in range(-1900,-1750,10)])
    for n,E in (('E2',E2),('E1',E1)):
        S=[]
        for i in range(0,3600):
            a=math.radians(i/10); p=(E[0]+473*math.sin(a),E[1]+473*math.cos(a))
            if bad(*p): continue
            q,ok=walk(p,E)
            if not ok: S.append((i/10,[round(v) for v in p],[round(v) for v in q]))
        # group
        last=None
        for s in S:
            if last is None or s[0]-last>.25: print(n,'start',s)
            last=s[0]; end=s
            nxt=[t for t in S if t[0]>s[0]]
            if not nxt or nxt[0][0]-s[0]>.25: print(n,'  end',s)
