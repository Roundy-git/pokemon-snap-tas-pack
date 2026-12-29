import pickle,math,collections
L=pickle.load(open('/srv/rv/log_full.p','rb')); from ds import AK
print(len(L),'steps not 1:',[(r[0],r[1]) for r in L if r[1]!=1][:20],'max err',max(r[2] for r in L))
T={}
for r in L:
    for m in r[5]:
        a=AK.get(m['an']); dx,dy,dz=[m['cx'][i]-m['loc'][i] for i in range(3)]; s,c=math.sin(m['yaw']),math.cos(m['yaw']); T.setdefault((a,round(m['at'],2)),[]).append((round(dx*c-dz*s,1),round(dy,1),round(dx*s+dz*c,1)))
for a in sorted({k[0] for k in T}): print(a,[(k[1],collections.Counter(v).most_common(2)) for k,v in sorted((k,v) for k,v in T.items() if k[0]==a)][::25])
pickle.dump(T,open('collraw.p','wb'))
