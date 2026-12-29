import pickle,glob
O=sum((pickle.load(open(f,'rb')) for f in glob.glob('/tmp/w/foc_*.p')),[]); print(len(O),{q:sum(o[0]>=q for o in O) for q in(80,90,100,110,120)})
def T(n,f):
    D={}
    for o in O: D.setdefault(f(o[5]),[]).append(o[0])
    print(n); [print('  ',k,len(v),'mean %.0f'%(sum(v)/len(v)),'80+ %.1f%%'%(100*sum(b>=80 for b in v)/len(v)),'90+',sum(b>=90 for b in v),'100+',sum(b>=100 for b in v),'110+',sum(b>=110 for b in v)) for k,v in sorted(D.items())]
T('phase',lambda k:int(k[2])); T('x',lambda k:int(k[1]//2)*2); T('px',lambda k:int(k[3]//3)*3); T('py',lambda k:int(k[4]//2)*2); T('suby',lambda k:int((k[4]%1)*5)/5)
T('subx',lambda k:int((k[3]%1)*5)/5); T('suby fine',lambda k:int((k[4]%1)*10)/10)
print(*sorted(O,reverse=True)[:12],sep='\n')
