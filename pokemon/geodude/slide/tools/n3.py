from p2 import *
v=sys.argv[1]; P=eval('dict(%s)'%sys.argv[2]); e=Biz('n3'+v,secs=66); r=R(e,'Hb'); sp=Sp(r,ks=('C_Left','C_Right')); sp.n=r.t()+8+P.get('w',0)
while r.t()<4100+P.get('w',0): r.st('',P.get('x',0),0)
while not sp.step(math.radians(P['h']),4098+P.get('ts',0),'A'):
    if r.t()>4200: print('nothing',r.t(),math.degrees(ang(e)[0])); sys.exit()
ap=r.last; r.sv=[(ap+150,'N%s150'%v)]
while r.t()<ap+250: sp.step()
i=[j for j,x in enumerate(r.L) if x[0]>=ap+150][0]; pickle.dump((e.log[:i],ap,r.L[:i]),open('/srv/bz/j/N%s150.p'%v,'wb'))
q=[(l[0]-ap,[round(c) for c in p[2]][::2],round(p[3],2),round(p[4],1)) for l in r.L for p in l[3] if p[0]==28 and l[0]>ap]; print(v,r.th,'ap',ap,' S',[x for i,x in enumerate(q) if i%20==0]); print(' items',[(l[0]-ap,[tuple(round(c) for c in p) for p in l[4]][-1:]) for l in r.L if l[0]>ap and l[4]][14::50]); print([(l[0]-ap,round(l[1][1],3),round(l[1][2],2)) for l in r.L][::50]); e.close()
