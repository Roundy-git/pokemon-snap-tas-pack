from sl import *
import collections; t0=time.time(); ph=[];M=[]
def look(E,y,p): return tuple(E[i]+20*c for i,c in enumerate((math.cos(p)*math.sin(y),math.sin(p),math.cos(p)*math.cos(y))))
for tag in sys.argv[1:]:
    d=pickle.load(open(f'/tmp/w/lin_{tag}.p','rb')); ax=round((d['px0'][0]-43.4)/.0576); 
    for A in range(math.floor((d['px0'][0]-43.95)/.0576),math.ceil((d['px0'][0]-42.95)/.0576)+1):
        for B in range(math.floor((d['px0'][1]-39.7)/.0345)-5,math.ceil((d['px0'][1]-39.05)/.0345)+1):
            ph.append(setpk(setf(hid,8,*d['E'],*look(d['E'],d['y0']+A*d['qx'],d['p0']+B*d['qy'])),2,t=25.0,yaw=2.7119998931884766)); M.append((tag,A,B))
r=prun(ph); print(len(ph),time.time()-t0); R=[(a['score'],a['clr'][2],a['tot'][2],m) for a,m in zip(r,M)]
print(sorted(collections.Counter(q[0] for q in R).items(),reverse=True)); print([q for q in R if q[0]>=4080]); pickle.dump(R,open('/tmp/w/gr.p','wb'))
