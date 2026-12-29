import pickle,math
D={}
for f in('a3a','a3b'):
    for r in pickle.load(open(f+'.log','rb')):
        for m in r['mons']:
            dx,dy,dz=[a-b for a,b in zip(m['cx'],m['loc'])]; c,s=math.cos(m['yaw']),math.sin(m['yaw']); 
            u=dx*c-dz*s; w=dx*s+dz*c
            D.setdefault((m['an'],round(m['at'],1)),[]).append((round(u,1),round(dy,1),round(w,1),m['fl']))
import statistics as S
for a in range(8):
    k=sorted(t for b,t in D if b==a); print(a,[(t,S.median(x[0] for x in D[a,t]),S.median(x[1] for x in D[a,t]),S.median(x[2] for x in D[a,t])) for t in k[::max(1,len(k)//14)]])
