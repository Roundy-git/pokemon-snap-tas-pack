from sl import *
def look(E,y,p): return tuple(E[i]+20*c for i,c in enumerate((math.cos(p)*math.sin(y),math.sin(p),math.cos(p)*math.cos(y))))
ph=[];M=[]
for tag in sys.argv[1:]:
    d=pickle.load(open(f'/tmp/w/lin_{tag}.p','rb')); X,Y=d['px0']
    for a,b,c,e_ in((43.5,43.75,39.05,39.25),(43.0,43.25,39.5,39.7)):
        for A in range(math.ceil((X-b)/.0576)-1,math.floor((X-a)/.0576)+2):
            # pitch zero drifts with yaw; scan wide enough
            for B in range(round((Y-e_)/.0345)-5,round((Y-c)/.0345)+4):
                ph.append(setpk(setf(hid,8,*d['E'],*look(d['E'],d['y0']+A*d['qx'],d['p0']+B*d['qy'])),2,t=25.0,yaw=2.7119998931884766)); M.append((tag,A,B))
r=prun(ph); print(len(ph),[(a['score'],a['clr'][2],a['tot'][2],m) for a,m in zip(r,M) if a['score']>=4080])
