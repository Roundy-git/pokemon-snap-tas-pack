import pickle,numpy as np,sys
N={0x80140a2c:'LOW',0x80140b44:'HR',0x80140c80:'HL'}
for t in ['n3','w15','w30','w45']:
    R=[]
    for r in pickle.load(open(f'/tmp/w/{t}.cz','rb')):
        z={N[u[58]]:np.array(P) for o,u,P,Y,g in r['z'] if u[58] in N and not g&1}
        if len(z)==3:
            c=np.array(r['P']); q=list(z.values()); R.append((r['f'],r['p'],{k:np.linalg.norm(v-c) for k,v in z.items()},max(np.linalg.norm(a-b) for a in q for b in q)))
    print(t,'closest pass (frame):',{k:min((x[2][k],x[0]) for x in R)[1]-R[0][0] for k in N.values()},'| when mean dist',[(d,round(min(R[:260],key=lambda x:abs(np.mean(list(x[2].values()))-d))[3])) for d in (4000,3000,2000,1500,1000)],'spread')
