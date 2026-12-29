from g import *
k=int(sys.argv[1]); e=Biz('a%d'%k)
for _ in range(10): e.step()
e.load('/srv/bz/w/vb5.State')
PL=[P((40,),(3,'C_Left'),(420,)),P((40,),(3,'C_Right'),(420,)),P((460,))][k]
L=play(e,PL); pickle.dump(L,open('a1_%d.p'%k,'wb'))
for S in L[::12]: print(k,S['i'],S['T'],round(S['p'],4),round(S['lat'],3),[round(x) for x in S['eye']],[round(x,2) for x in S['v']],hex(S['seed']),S['dr'],S['oth'],flush=True)
e.shot('/srv/bz/w/a1_%d.png'%k); e.close()
