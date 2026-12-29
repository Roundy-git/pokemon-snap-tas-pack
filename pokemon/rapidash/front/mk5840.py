import pickle,sys; sys.path.insert(0,'/srv/bz/py'); import mkbk2, tr
def load(f): return pickle.load(open(f,'rb'))
a,_=load('fin5.p'); b=load('oakb.p'); c=load('oak2b.p'); print(type(a[0]),a[0],a[-1],b[0],len(a),len(b),len(c))
L=[l if isinstance(l,str) else tr.fmt(*l) for l in a+b+c]+[mkbk2.line()]*150
mkbk2.write('/tmp/r/Rapidash5840.bk2',L,'Roundy'); print(len(L),L[292],L[-300])
