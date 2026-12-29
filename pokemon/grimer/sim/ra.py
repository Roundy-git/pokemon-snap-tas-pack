# re-aim recorded photos: coarse with the fast scorer, best ones with the game's scorer
import sys; A=sys.argv[:]; sys.argv=['x','1','2','1']
exec(open('/tmp/m/g9.py').read().split('\nif __name__')[0]); import struct,time
P=pickle.load(open('/tmp/m/%s.ph'%A[1],'rb')); topn=int(A[2]) if len(A)>2 else 8
def qof(p):
    m=[struct.unpack('>I5f',p[0x20+24*i:0x38+24*i]) for i in range(12)]; m=[v for v in m if v[0]>>19==88]; q=np.zeros(21); q[8+12]=-1
    for v in m:
        i=min(range(4),key=lambda i:{0:0,1:0,2:0,3:0}[i]) ; x,z=v[2]+500,v[4]+4000; i=2 if x<100 else (0 if z<900 else (1 if z<2000 else 3)); q[5+4*i:9+4*i]=[v[2],v[4],v[5],((v[0]>>13)&63)*36+min(35,round(v[1]))]
    return q
def re(p,yaw,pit):
    e=struct.unpack('>6f',p[8:32]); d=20.; q=bytearray(p); q[20:32]=struct.pack('>3f',e[0]+d*math.sin(yaw)*math.cos(pit),e[1]+d*math.sin(pit),e[2]+d*math.cos(yaw)*math.cos(pit)); return bytes(q)
def job(k):
    p=P[k]; q=qof(p); e=struct.unpack('>6f',p[8:32]); a=q[5+8]-e[0],q[6+8]-e[2]; y0=math.atan2(*a); t0=math.atan2(870-e[1],math.hypot(*a)); C=[]
    for i in range(-14,15):
        for j in range(-12,13):
            q[3]=y0+.014*i; q[4]=t0+.014*j; C.append((score(2,q,e[:3])[0],q[3],q[4]))
    C.sort(reverse=True); return k,C[:topn]
if __name__=='__main__':
    t0=time.time()
    with Pool(4) as o: R=o.map(job,list(P),chunksize=2)
    J=[(k,c) for k,C in R for c in C]; S=ver.oracle.prun([re(P[k],c[1],c[2]) for k,c in J]); B={}
    for (k,c),s in zip(J,S):
        if k not in B or s['score']>B[k][0]: B[k]=(s['score'],s['same'],s['clr'][:4],s['tot'][:4],round(c[0]),c[1],c[2])
    for k,b in sorted(B.items(),key=lambda z:-z[1][0])[:14]: an=[struct.unpack('>I5f',P[k][0x20+24*i:0x38+24*i]) for i in range(1)][0]; print(k,b[:5],[round(v,3) for v in b[5:]],'an',(an[0]>>13)&63,round(an[1],1))
    pickle.dump(B,open('/tmp/m/%s.ra'%A[1],'wb')); print(len(P),'%.0fs'%(time.time()-t0))
