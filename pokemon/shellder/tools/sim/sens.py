import sys; A0=sys.argv; exec(open('vw.py').read().split("if __name__")[0])
d=pickle.load(open('/tmp/cl/st/live_%s.x'%A0[1],'rb')); b=d['b']; sl={}
for n in range(12):
    w,at,x,y,z,yw=struct.unpack('>I5f',b[0x20+24*n:0x38+24*n])
    if w>>19==90: sl[(round(x),round(z))]=n
S=sorted(sl.values()); print('slots',S,'anim',struct.unpack('>f',b[0x24+24*S[0]:0x28+24*S[0]]))
def sf(b,o,v): return b[:o]+struct.pack('>f',v)+b[o+4:]
def gf(b,o): return struct.unpack('>f',b[o:o+4])[0]
def an(b,k):
    for n in S: b=sf(b,0x24+24*n,(gf(b,0x24+24*n)+k)%79)
    return b
def yw(b,i,k): o=0x34+24*S[i]; return sf(b,o,gf(b,o)+k*math.radians(6))
def ey(b,k): return sf(sf(b,12,gf(b,12)+k),24,gf(b,24)+k)
V=[('real',b)]+[('anim %+d'%k,an(b,k)) for k in (-8,-6,-4,-2,2,4,6,8,12)]+[('S%d hit %+d'%(i+1,k),yw(b,i,k)) for i in (0,2) for k in (-2,-1,1,2)]+[('S2 turn %+d'%k,yw(b,1,k)) for k in (3,30)]+[('eye y %+d'%k,ey(b,k)) for k in (-3,3,6,10,15)]
no=b[:0x140]+b'\xff'+b'\0'*15+b[0x150:]; V.append(('no ball',no)); y0,p0=getv(b); X=[]
for n,c in V:
    for dy in (-.008,0,.008):
        for dp in (-.01,0,.01): X.append((n,setv(c,y0+dy,p0+dp)))
R=prun([x for _,x in X],n=1); o={}
for (n,_),s in zip(X,R): o.setdefault(n,[]).append((s['score'],s['same']))
for n,q in o.items(): print(n,'best',max(q),'mean top3 %.0f'%(sum(sorted([a for a,_ in q])[-3:])/3))
