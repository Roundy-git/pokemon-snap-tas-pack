from T import *
g=G('w2',60); N='C3_106_175_102'; g.load(N); g.ev=dict(pickle.load(open('st/%s.p'%N,'rb'))[2]); o=[]
for i in range(75):
    g.step('R A' if i==5 else 'R B' if i in(6,7,10,15,20,25,30,35,40,45,50,55) else 'R'); it=items(g.e); o.append((i,[(a['id'],a['st']) for a in it]))
p=None
for i,x in o:
    if x!=p: print(i,x)
    p=x
g.e.close()
