import sys; from w2 import *; from oracle import prun,setf
exec(open('ra.py').read().split('# put LOW')[1].split('Q=[]')[0].join(['#','']))
f,hl,lw=sys.argv[1:4]; ay,ap=map(float,sys.argv[4:6]); DZ=list(map(float,sys.argv[6:])); N=5; st=.0025
x=[x for x in sorted(pickle.load(open(f,'rb')),key=lambda x:-x[0][1]) if abs(x[2][0]['HL'][2]-float(hl))<1 and abs(x[2][0]['LOW'][2]-float(lw))<1][0]
r=x[3]; E=struct.unpack('>3f',r[8:20]); Q=[];K=[]
for dz in DZ:
    q=r[:8]+struct.pack('>3f',E[0],E[1],E[2]+dz)+r[20:]
    for a in range(-N,N+1):
        for b in range(-N,N+1): K.append((dz,a,b)); Q.append(mk(q,x[2][0]['LOW'][-1],ay+a*st,ap+b*st))
R=prun(Q,n=4)
for dz in DZ:
    l=sorted([(o['score'],round(ay+a*st,4),round(ap+b*st,4)) for (d,a,b),o in zip(K,R) if d==dz and o['ctr'][0]>=max(o['ctr'][1:3])],reverse=True); print(f,hl,lw,'z',round(E[2]-6000+dz,1),l[:4],flush=True)
