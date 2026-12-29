from ds import *
w=wb(open('st/w_l3.wb','rb').read()); g=G('d5',50); g.load('l3'); it_=[q for q in w.it if q.state==1][0]; k=0; S=[]
q=cpw(w); j=[i for i in range(8) if w.it[i].state==1][0]
for _ in range(60): e0=q.it[j].hit; S.append((q.it[j].state,q.it[j].hit,*[round(v,1) for v in q.it[j].pos],*[round(v,1) for v in q.it[j].vel])); wstep(q,0,0,0)
for _ in range(48):
    n=g.step(''); k+=n; I=[t for t in g.items() if t['st'] and t['p'][2]-3000>-1300 ]
    print(k,[(t['st'],round(t['p'][0]+10000,1),round(t['p'][1],1),round(t['p'][2]-3000,1),*[round(v,1) for v in t['v']]) for t in I],S[k] if k<60 else '')
g.e.close()
