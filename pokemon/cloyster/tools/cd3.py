from T import *
g=G('w2',100); N='C3_106_175_102'; r=[]
for a in (5,6):
  for d in (44,45,46,47,48):
    g.load(N); n0=0; o=[]
    for i in range(a+d+5):
        c='A' if i in(a,a+d) else ''; T=g.T; g.step(('R '+c).strip()); o.append(len(items(g.e)))
        if i in(a,a+d): r.append((a,d,T))
    r.append(('n',next((i for i in range(a,a+d+5) if o[i]),None),o[-1],next((i for i in range(6,a+d+5) if o[i]>1),None)))
print(r); g.e.close()
