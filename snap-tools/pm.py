import pickle,glob,sys
O=sum((pickle.load(open(f,'rb')) for f in glob.glob('/tmp/w/ph2_*.p')),[]); print(len(O),{b:sum(o[6]>=b for o in O) for b in(80,90,100,110,120,130)})
def h(i,w,cond=lambda o:1):
    D={}
    for o in O:
        if cond(o): D.setdefault(int(o[i]//w)*w,[]).append(o)
    for k,v in sorted(D.items()): print('  ',k,len(v),'mean %.0f'%(sum(o[6] for o in v)/len(v)),'tot %.0f'%(sum(o[5] for o in v)/len(v)),*('%d+ %.1f%%'%(b,100*sum(o[6]>=b for o in v)/len(v)) for b in(90,100,110,120)))
print('cart x'); h(0,5); print('idle'); h(1,4,lambda o:-2125<o[0]<-2085); print('px');h(2,3); print('py'); h(3,1)
