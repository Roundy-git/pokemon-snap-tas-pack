from humn import *
p=int(sys.argv[1]); rnd=random.Random(900+p); j=lambda s:int(round(rnd.gauss(0,s))); T=[]
f=[1300+j(25)]; f.append(f[0]+120+j(15)); f.append(f[1]+120+j(15)); k=f'ns{p}'
T=[dict(tag=k,seed=rnd.randrange(1,2**31),fl=f,ap=-9,c1=99999,c2=99999,c1x=-370+rnd.gauss(0,10),gap=32+abs(j(8)),nor=1,lim=4300,xf=98.6+rnd.gauss(0,2),dr=30,z=140,s=232,x0=358.98,y0=-46.1,y1=-.016,q=.772)]
R=go(T,k,t=150); pickle.dump((T,R),open(f'/tmp/w/bz/{k}.p','wb')); r=R[k]; print(k,T[0]['seed'],r.get('i'),info(r['p']) if 'p' in r else '')
