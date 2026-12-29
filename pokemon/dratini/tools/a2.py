from g import *
k=int(sys.argv[1]); e=Biz('b%d'%k)
for _ in range(10): e.step()
e.load('/srv/bz/w/vb5.State')
# 0: right turn, back; 1: with R after; 2: burn tests: pester ball smoke
PL=[P((40,),(3,'C_Right'),(170,),(3,'C_Left'),(1000,)),P((40,),(3,'C_Right'),(170,),(3,'C_Left'),(20,),(1000,'R')),P((40,),(3,'C_Right'),(170,),(3,'C_Left'),(30,),(3,'B'),(100,),(3,'A'),(100,),(3,'C_Down'),(300,))][k]
L=[]; saved=0
for i,(b,x,y) in enumerate(PL):
    e.step(b,x,y); S=full(e); S['i']=i; S['b']=b; L.append(S)
    if S['bi']==6 and not saved and k==0: e.save('/srv/bz/w/v6L.State'); saved=i; print(k,'saved',i)
    if S['p']>6.1: break
pickle.dump(L,open('a2_%d.p'%k,'wb'))
e.shot('/srv/bz/w/a2_%d.png'%k); e.close()
def step1(s): return (s*0x343FD+0x269EC3)&0xffffffff
def dist(a,b,m=3000):
    n=0
    while a!=b and n<m: a=step1(a); n+=1
    return n
ps=L[0]['seed']
for j,S in enumerate(L):
    if S['seed']!=ps or j%60==0: print(k,S['i'],S['b'],S['T'],round(S['p'],4),round(S['lat'],2),[round(x) for x in S['eye']],[round(x,2) for x in S['v']],'calls',dist(ps,S['seed']),[(d[1],d[2][0],d[3],d[4]) for d in S['dr']],S['oth'],flush=True); ps=S['seed']
