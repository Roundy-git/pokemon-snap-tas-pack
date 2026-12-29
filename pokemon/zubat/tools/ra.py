import sys; from w2 import *; from oracle import prun,setf
# real scorer aim grid for the best throws found
C=[]
for f in sys.argv[1:]:
    seen=set()
    for x in sorted(pickle.load(open(f,'rb')),key=lambda x:-x[0][1])[:12]:
        k=tuple(x[2][0][k][2] for k in('HL','LOW'))
        if k in seen or len(seen)>=3: continue
        seen.add(k); C.append((f,x))
# put LOW first (main) and re-aim
def mk(r,slot,y,t):
    p=bytearray(r); a=p[0x20:0x38]; b=p[0x20+24*slot:0x38+24*slot]
    ent=[bytes(p[0x20+24*i:0x38+24*i]) for i in range(12)]; ent=[ent[slot]]+[e for i,e in enumerate(ent) if i!=slot]; p[0x20:0x20+288]=b''.join(ent); p=bytes(p)
    E=struct.unpack('>3f',p[8:20]); return setf(p,20,E[0]+20*math.cos(t)*math.sin(y),E[1]+20*math.sin(t),E[2]+20*math.cos(t)*math.cos(y))
Q=[];K=[]
for i,(f,x) in enumerate(C):
    B=x[0]; s=x[2][0]['LOW'][-1]
    for dy in np.arange(-.024,.025,.004):
        for dp in np.arange(-.032,.033,.004): K.append((i,B[2]+dy,B[3]+dp)); Q.append(mk(x[3],s,*K[-1][1:]))
R=prun(Q,n=4); S={}
for k,o in zip(K,R): S[(k[0],round(k[1],3),round(k[2],3))]=o['score']
for i,(f,x) in enumerate(C):
    G=sorted([(v,k[1:]) for k,v in S.items() if k[0]==i],reverse=True); top=G[0][0]; ok=[k for v,k in G if v>=top-10]
    print(f,'sim',x[0][1],'real best',top,'n within 10:',len(ok),'aims',ok[:5],'thr',[round(v,4) for v in x[1][1:4]],'dips',[x[2][0][k][2] for k in('HL','LOW')],flush=True)
