from sl import *
M={};ph={}
for i in(1,2,3): a,b=pickle.load(open(f'/tmp/w/bz/n2_{i}.p','rb')); M.update(a); ph.update(b)
def view(E): d=[E[i+3]-E[i] for i in range(3)]; return math.atan2(d[0],d[2]),math.asin(d[1]/20)
def look(E,y,p): return tuple(E[i]+20*c for i,c in enumerate((math.cos(p)*math.sin(y),math.sin(p),math.cos(p)*math.cos(y))))
P=[];K=[];hx=.0003125;hy=.0001875;seen=set()
for k,p in ph.items():
    E=struct.unpack('>6f',p[8:32]); y,q=view(E); key=(round(E[0],3),round(y/hx%1,2),round(q/hy%1,2))
    if key in seen: continue
    seen.add(key)
    for Y,Q,wy,wq in((-44.335,.765,.04,.028),(-44.62,1.04,.03,.02)):
        for a in range(math.ceil((y-math.radians(Y+wy))/hx),math.floor((y-math.radians(Y-wy))/hx)+1):
            for b in range(math.ceil((q-math.radians(Q+wq))/hy),math.floor((q-math.radians(Q-wq))/hy)+1): P.append(setf(p,20,*look(E,y-a*hx,q-b*hy))); K.append((k,a,b))
print(len(seen),len(P)); r=prun(P); J=[a['tot'].index(max(a['tot'])) for a in r]; H=[(a['score'],a['clr'][j],a['tot'][j],k) for a,k,j in zip(r,K,J) if a['score']>=4080]; print(H,max(a['clr'][j]/a['tot'][j] for a,j in zip(r,J))); pickle.dump((H,M),open('/tmp/w/bz/n2h.p','wb'))
