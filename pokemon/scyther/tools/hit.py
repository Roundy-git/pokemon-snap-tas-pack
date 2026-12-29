from look import *
import sys,pickle,time
tag,F,n,ix,iy=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:6]); ST=sys.argv[6] if len(sys.argv)>6 else 'Z_48.7_4.3'
r0=pickle.load(open(F,'rb'))[n]; L=[list(q) for q in r0[4]]; a=[i for i,q in enumerate(L) if 'A' in q[0].split()][0]
def aim(p): v=struct.unpack('>6f',p[8:32]); d=[v[i+3]-v[i] for i in range(3)]; return math.atan2(d[0],d[2]),math.asin(d[1]/20)
a0=aim(r0[-1]); e=Biz('t'+tag,secs=58); t=time.time(); e.step(); X=[0,0]; W=list(range(a-14,a-1)); out=[]
def app(X):
    M=[list(q) for q in L]
    for ax,tot in ((1,X[0]),(2,X[1])):
        rem=tot; s=1 if tot>0 else -1; g=0
        cur=[M[i][ax] for i in W]
        while rem and g<4000:
            g+=1; j=min(range(len(W)),key=lambda j:abs((cur[j]+s)-sum(cur[max(0,j-1):j+2])/len(cur[max(0,j-1):j+2]))+ (99 if abs(cur[j]+s)>80 else 0)+(50 if abs(cur[j])<8 else 0)); cur[j]+=s; rem-=s
        for i,c in zip(W,cur): M[i][ax]=c
    return M
seen={}
for it in range(14):
    if time.time()-t>50: break
    M=app(X); e.load('/srv/bz/w/%s.State'%ST); e.c={}
    for b,x,y in M: e.step(b,x,y)
    ph=e.rd(0x800B0598,0x3a0*3); y,p=aim(ph); g=((y-a0[0])/.0003125,(p-a0[1])/.0001875); print(tag,it,X,'got %.1f %.1f want %d %d'%(*g,ix,iy),flush=True); out.append((0,0,0,0,[tuple(q) for q in M],ph)); er=(ix-g[0],iy-g[1])
    if abs(er[0])<.6 and abs(er[1])<.6: break
    X=[X[0]-round(er[0]),X[1]+round(er[1])]
    if tuple(X) in seen: X[1]+=1
    seen[tuple(X)]=1
pickle.dump(out,open('/tmp/sy/hit_%s.p'%tag,'wb')); e.close()
