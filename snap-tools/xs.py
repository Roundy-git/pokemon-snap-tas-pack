import pickle,sys
R=pickle.load(open(f'/tmp/w/scored_{sys.argv[1]}.p','rb')); D={};T={};S={}
for r in R:
    for s,q in zip(r['shots'],r['sc']): D.setdefault(round(s[2]/4)*4,[]).append(q); T.setdefault(round(s[1]/2)*2,[]).append(q); S.setdefault(r['stop'][1][2]//5*5,[]).append(q)
for n,X in(('cart',D),('beat',T),('stopz',S)):
  for k,v in sorted(X.items()): print(n,k,len(v),'med',sorted(x[0] for x in v)[len(v)//2],'bonus %.0f'%(sum(x[1] for x in v)/len(v)),[sum(x[0]>=t for x in v) for t in(4400,4430,4450,4470)],'front',round(sum(x[2] for x in v)/len(v)),round(sum(x[3]-x[2] for x in v)/len(v)))
