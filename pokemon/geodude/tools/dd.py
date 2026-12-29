from raw import *
D=[(k,i,o) for k in range(4) for i,o in enumerate(pickle.load(open('/srv/bz/j/c2%d.p'%k,'rb')))]
S=prun([o[2] for _,_,o in D]); R=sorted([(s['score'],s['same'],s['clr'][0],s['tot'][0],s['clr'][1],s['tot'][1],k,i)+o[3] for s,(k,i,o) in zip(S,D)],key=str,reverse=True); print(len(R)); [print(r) for r in R[:14]]
