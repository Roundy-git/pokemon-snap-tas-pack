import pickle,glob,sys
O=sum((pickle.load(open(f,'rb')) for f in glob.glob(sys.argv[1])),[]); W=[2,3,1.5,1,1,.5]; n=['front z','cart x','idle','beat','px','py']
print(len(O),{t:sum(o[0]>=t for o in O) for t in(4450,4470,4480,4490,4500,4510)})
for i in range(6):
    pass
    D={}
    for o in O: D.setdefault(round(round(o[2][i]/W[i])*W[i],1),[]).append(o[0])
    print(n[i],' '.join(f"{k}:{len(v)}/{100*sum(x>=4470 for x in v)/len(v):.1f}%/{sum(x>=4490 for x in v)}/{sum(x>=4500 for x in v)}" for k,v in sorted(D.items())))
for o in sorted(O,reverse=True)[:14]: print(o[0],[round(x,1) for x in o[2]])
