from T import *
g=G('x'+sys.argv[1],100); N=sys.argv[2]; g.load(N); g.ev=dict(pickle.load(open('st/%s.p'%N,'rb'))[2]); seen={}; O3=[v[2] for v in g.ev.values()]
for i in range(int(sys.argv[3])):
    for m in g.mons():
        if m['o'] in O3: continue
        k=(m['o'],m['id']); s=(round(m['x']),round(m['y']),round(m['z']),round(m['yaw'],2),round(m['at'],1),hex(m['fl']))
        if k not in seen: print(N,'i',i,'T',g.T,'q%.3f'%g.q()[0],'NEW',m['id'],hex(m['o']),s,flush=True); seen[k]=[i,s]
        elif i-seen[k][0]>=20: seen[k]=[i,s]; print(N,'i',i,m['id'],hex(m['o']),s,flush=True)
    g.step('R')
g.e.close()
