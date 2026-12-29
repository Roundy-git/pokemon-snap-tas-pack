import pickle,sys
L=pickle.load(open(sys.argv[1],'rb')); last={}
for n,t,m,c,P in L:
    if c is None: continue
    for p in P:
        if p['id']!=16: continue
        if p['P'] is None: continue
        k=(p['hdr'],p['beh'],p['sp'],p['flags']&3,p['P'] if 0 else 0); o=p['obj']
        if last.get(o)!=k:
            last[o]=k; print(n,t,m[8:24],hex(o),'beh',p['beh'],'hdr',hex(p['hdr']),'sp',p['sp'],'fl',hex(p['flags']),[round(x) for x in p['P']],'eye',[round(x) for x in c[0]],'d',round(p['dist']))
print(L[-1][:3],L[-1][3])
