from T import *
g=G('w2',60); N='C3_106_175_102'; g.load(N); g.ev=dict(pickle.load(open('st/%s.p'%N,'rb'))[2])
for a,b in(('A','A'),('A','B'),('B','A'),('B','B')):
    g.load(N); o=[]; 
    for i in range(62):
        # press every other step from 38
        c=a if i==5 else (b if i>=38 and i%2==0 else ''); g.step(('R '+c).strip()); o.append(len(items(g.e)))
    print(a,b,'second appears at',next((i for i in range(6,62) if o[i]>1),None),'after press at 5')
g.e.close()
