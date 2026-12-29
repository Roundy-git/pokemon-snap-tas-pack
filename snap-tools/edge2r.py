import pickle,glob
O=sum((pickle.load(open(f,'rb')) for f in glob.glob('/tmp/w/edge2_*.p')),[]); D={}
for o in O: m,_,_,px,_=o[5]; D.setdefault((m,round(px*2)/2 if m!='mid' else 0),[]).append(o[0])
for k in sorted(D): v=D[k]; print(k,len(v),'mean %.0f'%(sum(v)/len(v)),{q:sum(b>=q for b in v) for q in(70,80,90,100,110,120)})
print(*sorted(O,reverse=True)[:12],sep='\n')
