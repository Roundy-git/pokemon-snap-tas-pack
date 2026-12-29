from ks import *
import sys
mi=int(sys.argv[1]); L.sete(0.04,0); secs=float(sys.argv[2]); mode=int(sys.argv[3]); Tl,Th=float(sys.argv[4]),float(sys.argv[5]); sd=int(sys.argv[6]); 
lo,hi=(float(sys.argv[9]),float(sys.argv[10])) if len(sys.argv)>9 else (1.31,1.995)
r=search(mi,sd,secs,mode,Tl,Th,lo,hi,it=int(sys.argv[8]) if len(sys.argv)>8 else 700); r=r[np.argsort(-r[:,11])]; pickle.dump((mi,r),open('/tmp/w/g_%s_%d_%d.p'%(sys.argv[7],mi,sd),'wb'))
import collections
seen=[]
for x in r:
    E=eye(x[0],x[1])
    if any(math.dist(E,e)<60 and abs(x[2]-w)<.2 and abs(x[4]-t)<25 for e,w,t in seen): continue
    seen.append((E,x[2],x[4])); s,ex,o=score(mi,x); ph=[h(i,x[5+i],x[4]) for i in range(6)]
    print(mi,int(ex),len(r),'m%.3f c%.2f yaw%.2f pit%.2f T%d'%tuple(x[:5]),[round(z) for z in E],'clr',o[:,3],'y',[round(a[0]) for a in ph],'ph',ph[mi][1]) 
    if len(seen)>=6: break
