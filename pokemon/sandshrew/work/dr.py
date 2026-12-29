from ride import *
import sys
b,f=sys.argv[1],sys.argv[2]; g=G('dr'+b,100); g.load(b); w=ldb(open('st/%s.wb'%b,'rb').read()); w.nrand=0; I=pickle.load(open(f,'rb')); R=[tuple(x) for x in I[1]]; k=int(sys.argv[3]); 
L=[tuple(u) for u in lst(w,R[k:k+1])[0]]+[(0,0,0)]*0; TL=int(sys.argv[4]); L=L[TL:]
REC=hook(g); t0=g.z.t; ZE,i,note=feed(g,w,L,'dr'+b,60); g.e.close(); of=OFFW[g.z.blk]; print(i,len(L)); pickle.dump((REC,[]),open('dr_%s.rec'%b,'wb')); n=0
P=None
for t in range(t0+1,g.z.t+1):
    r=REC.get(g.z.blk*100000+t); 
    if not r: continue
    z=ZE[t-t0]; M=[m for m in r[2] if m[0]==27][1:]; V=[z.v[4],z.v[5]]
    d=[(round(m[3][0]-0-v.x,3),round(m[3][2]-v.z,3)) for m,v in zip(M,V)]
    dist=math.hypot(V[0].x-V[1].x,V[0].z-V[1].z); D=(d[0][0]-(P[0][0] if P else 0),d[1][0]-(P[1][0] if P else 0))
    if P and (abs(D[0])>.02 or abs(D[1])>.02) and n<25:
        n+=1; print(t-t0,'mid %.2f'%r[1],d,'dist %.2f'%dist,[(m[1],m[2]) for m in M],[(SN[v.st],round(v.at,1),round(v.x,2),round(v.z,2),round(v.yaw,3)) for v in V],[round(m[4],3) for m in M])
    P=d
