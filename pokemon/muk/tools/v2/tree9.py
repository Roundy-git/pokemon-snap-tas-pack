from p5 import *
from f2n import F2N
W_=lambda a:(a+math.pi)%(2*math.pi)-math.pi
def F3i(x,z,y): cd=math.atan2(-522-x,3790-z); e=abs(W_(y-cd)); return F3(x,z,cd)-(0 if e<.2 else (e-.2)*2000)
src,tag,TM=sys.argv[1],sys.argv[2],int(sys.argv[3]); b=3; t0=time.time()
c=C3(tag,{1:(930,-220,260),2:(800,1380,75),3:(-150,2955,50,-.3,.55)}); c.load(pickle.load(open(src+'.p','rb'))); T=c.T(); g=c.gw(b); c.mk[b]=1; W=c.gw(b); c.mk[b]=0
p=P3(c); td,v=p.cur(b); v=tuple(map(float,v)); print(src,info(c),'decision in',td-T,[round(x,2) for x in v],flush=True)
L=[(td-T,v,())]; seen={}; A=[]
while L and time.time()-t0<80:
    N=[]
    for t,q,pth in L:
        for ch in range(3):
            n,e=g.walk(q,ch); e=tuple(map(float,e)); tt=t+n+(0 if n>=144 else 72); k=(round(e[0]/12),round(e[1]/12),round(e[2]*4)%25)
            if tt>TM: continue
            for m in range(3,int(n)+1,3):
                u=tuple(map(float,g.walk(q,ch,m)[1])); f=F3i(*u)
                if f>-30:
                    tr=sum(int(W.walk(u,h)[0])<12 for h in range(3)); A.append((t+m,round(f),tr,[round(x,2) for x in u],pth+(ch,),m))
            if k in seen and seen[k]<=tt: continue
            seen[k]=tt; N.append((tt,e,pth+(ch,)))
    L=N
print(len(A),'%.0fs'%(time.time()-t0)); A.sort(key=lambda a:a[0])
bf=-99
for a in A:
    s=a[1]+6*a[2]
    if s>bf: bf=s; print(a)
print('good',sum(a[1]>=-24 and a[2]>=2 for a in A)); pickle.dump(A,open(tag+'.p','wb')); c.e.close()
