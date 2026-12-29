import sys,math; sys.path.insert(0,'/tmp')
exec(open('/tmp/o.py').read().split("for a in (0x40dfe4")[0])
D=0x40e7dc
print([round(f(D+4+4*i),1) for i in range(4)],w(D+0x14),hex(w(D+0x1c)))
wp=[f(D+4+4*i) for i in range(3)]
gf=w(D)-W; mv=w(gf+0x18)-W; print(hex(gf),'lines',w(gf+0x14),'dur',w(gf+0x1c))
L=[]
for a in range(mv,mv+0x1000,4):
    n=struct.unpack('>h',d[a+2:a+4])[0]
    if d[a]==2 and d[a+1]==0 and 2<n<60 and 0x80100000<=w(a+8)<0x80130000 and 0x80100000<=w(a+16)<0x80130000 and w(a+8)<w(a+16)+0x1000:
        n,P=rd(a); L.append((n,P)); print(hex(a),n,[tuple(round(c/100,1) for c in bs(P,n,i/10)) for i in range(11)])
g=0x80102cc4-W; 
nx=[rd(0x3fc724),rd(0x3fc9bc)]
def lane(t):
    if t<1: s=L[:2]; o=(0,0,0); 
    else: s=nx; o=(0,0,40); t-=1
    q=[bs(P,n,min(t,.999)) for n,P in s]
    return [sum(p[j] for p in q)/2/100+o[j] for j in range(3)]
for a in (0x40dfe4,0x40e014,0x40e044,0x40e074,0x40e0a4):
    n,P=rd(w(a+0x2c)-W); s=bs(P,n,0)
    r=[(i/200,math.dist(lane(i/200),s)) for i in range(400)]
    k=next(((t,x) for t,x in r if x<7),None)
    print(hex(a),[round(c,1) for c in s],'min',round(min(x for _,x in r),1),'first<7',k,[round(c,1) for c in lane(k[0])] if k else '')
