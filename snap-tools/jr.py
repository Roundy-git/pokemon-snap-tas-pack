import pickle,glob,sys
O=sum((pickle.load(open(f,'rb')) for f in glob.glob(sys.argv[1])),[])
def show(name,key):
    D={}
    for o in O: D.setdefault(key(o),[]).append(o[0])
    print(name)
    for k,v in sorted(D.items()): v.sort(); print('  ',k,len(v),'med',v[len(v)//2],'max',v[-1],{t:'%d (%.2f%%)'%(sum(x>=t for x in v),100*sum(x>=t for x in v)/len(v)) for t in(4400,4450,4470,4490,4500,4510)})
show('all',lambda o:0); show('front z',lambda o:round(o[2][4][2]/8)*8); show('cart x',lambda o:round(o[2][2]/3)*3); show('idle',lambda o:int(o[2][3]//2)*2)
show('px',lambda o:round(o[4])); show('py',lambda o:round(o[5]))
