import pickle,sys; sys.path.insert(0,'/srv/bz/py'); sys.path.insert(0,'/srv/bz'); import mkbk2, tr
load=lambda f:pickle.load(open(f,'rb')); a,_=load('fullB.p'); b=load('oake.p'); L=[l if isinstance(l,str) else tr.fmt(*l) for l in list(a)+list(b)]+[mkbk2.line()]*150
mkbk2.write('/tmp/r/Charmander6590.bk2',L,'Roundy'); print(len(L),len(a),len(b),a[0],L[292]); E=len(L)
open('len.txt','w').write(str(E-1))
