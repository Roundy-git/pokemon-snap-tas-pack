from real import *
a,src,out,R=sys.argv[1:5]; B=pickle.load(open(a,'rb')); acts=B[0][1]
g=G('c'+out); g.load(src); w=ldw('w_%s.p'%src); L=[]; play(g,acts,w,log=L); b='R' if R=='1' else ''
while len(g.mons())<3: g.step(b)
for _ in range(4): g.step(b)
cap(g,out); print('q',g.z.blk+g.z.m,len(g.inp),[(round(m['x']),round(m['z']),ANN[m['an']],round(m['pd'])) for m in g.mons()],'cart',[round(v) for v in W(g.z)],'thr',g.z.thr,'items',[(i['id'],i['st'],round(i['rest'],2),[round(v) for v in i['p']]) for i in g.items()],'err',g.last); 
t=[]
for k in range(300):
    g.step('')
    if k%50==0: print(k,round(g.z.blk+g.z.m,2),[(round(m['x']),round(m['z']),ANN[m['an']]) for m in g.mons()],flush=True)
g.e.close()
