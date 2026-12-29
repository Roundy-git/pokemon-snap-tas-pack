from ds import *
g=G('lf',50); g.load('m6'); w=wb(open('st/w_m6.wb','rb').read()); of=OFFW[5]
print('game',[(t['st'],round(t['rest'],1),round(t['p'][0]-of[0])) for t in g.items()],'sim',[(q.state,round(q.rest,1),round(q.pos[0])) for q in w.it if q.state])
q=cpw(w); p=None; 
for k in range(1,60):
    wstep(q,0,0,0); s=[round(i.pos[0]) for i in q.it if i.state]
    if s!=p: print('sim',k,s,[(round(i.rest,1)) for i in q.it if i.state]); p=s if len(s)!=(len(p) if p else 0) else s
    n=1
p=None; t0=g.z.t; R=[]
for k in range(60):
    g.step(''); s=len(g.items()); R.append((g.z.t-t0,s,[round(t['rest'],1) for t in g.items()]))
for a,b in zip(R,R[1:]):
    if a[1]!=b[1]: print('game',a,b)
g.e.close()
