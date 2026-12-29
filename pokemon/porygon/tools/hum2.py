from ra import *
D=pickle.load(open('vt.p','rb'))
for k,v in D.items():
    G=grid(v[2],[-.28,-.26,-.24,-.22,-.20],[.125,.135,.145]); print(k[1],sum(g[0]>=5810 for g in G),'of 15',sorted((g[0] for g in G),reverse=True)[:4],flush=True)
