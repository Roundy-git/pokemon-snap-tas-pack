import pickle,sys; sys.path.insert(0,'/tmp/w/emu')
L=pickle.load(open('/tmp/w/emu/log3.p','rb')); print(len(L),L[0].keys() if isinstance(L[0],dict) else type(L[0])); last={}
for S in L:
    for p in S['p']:
        if p['id'] in(16,) and p['P']:
            u=p['ud']; k=(u[0xf4//4],u[0x10c//4]&0xffff,p['flags']&3)
            if last.get(p['obj'])!=k: last[p['obj']]=k; print(S['f'],round(S['ms'][1]/1,0),hex(p['obj']),'beh',u[0x22],hex(k[0]),'sp',k[1],'fl',k[2],[round(x) for x in p['P']],'eye',[round(x) for x in S['eye']])
    
print(set(p['id'] for S in L for p in S['p']))
