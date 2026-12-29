from n1 import *
import sys
B=dict(pre=12,dT=1,wait=46,mn=(0,-100,24),dM=1,k1=1,a2=(-128,-8))
LA=(-35,-65,7); SH=-20; F=4888
def ang(p): v=struct.unpack('>6f',p[8:32]); d=[v[3+i]-v[i] for i in range(3)]; return math.atan2(d[0],d[2]),math.asin(d[1]/20)
def tgt():
    P=[r for r in pickle.load(open('/tmp/w/g5_f.p','rb')) if r[1]==F][0][2]; y,t=ang(P); return y+.0437,t-.0465,P
def bell(tot,n):
    w=[math.sin(math.pi*(i+.5)/n)**2 for i in range(n)]; s=sum(w); v=[int(round(tot*a/s)) for a in w]
    r=int(round(tot))-sum(v); i=n//2; k=0
    while r: v[(i+k)%n if k<n else i]+=1 if r>0 else -1; r-=1 if r>0 else -1; k=(-k if k>0 else -k+1)
    return v
def full():
    L,s=mkn(last=LA,**B); assert s==SH; return L
if __name__=='__main__':
    g=H('f1'); e=g.e; L=full(); r4.IN[:]=L; print([(i,L[i]) for i in range(4700,4895) if L[i]!=L[i-1]])
    e.load('/srv/bz/w/md2_4_4640.st')
    for i in range(4641,4711): e.step(*L[i])
    e.save('/srv/bz/w/fa.st')
    for sx,sy in ((0,0),(20,0),(0,20)):
        e.load('/srv/bz/w/fa.st')
        for i in range(4711,F+6):
            b=L[i][0]; x=y=0
            if 4840<=i<4860: x,y=sx,sy
            e.step(b,x,y)
        p=g.photo(); print(sx,sy,ang(p),struct.unpack('>3f',p[8:20]),getattr(g,'z',''))
    Y,T,P=tgt(); print('target',Y,T,struct.unpack('>3f',P[8:20])); g.e.close()
