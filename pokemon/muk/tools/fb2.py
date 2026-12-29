from ft import *; sys.path.insert(0,'/tmp/w/emu')
from oracle import prun
tag,ns,seed,secs,src,ty,tp=sys.argv[1],[int(v) for v in sys.argv[2].split(',')],int(sys.argv[3]),float(sys.argv[4]),sys.argv[5],float(sys.argv[6]),float(sys.argv[7]); rng=random.Random(seed); t=time.time()
c=C3(tag,{1:(930,-220,260),2:(800,1380,75),3:(-150,2955,50,-.3,.55)}); S=pickle.load(open(src+'.p','rb')); O=[]; bx,by=float(sys.argv[8]),float(sys.argv[9])
while time.time()-t<secs:
    n=rng.choice(ns); Sx=bx+rng.gauss(0,45); Sy=by+rng.gauss(0,12); sx=rng.choice((9,10,11,12)); sy=rng.choice((2,3,4)); xs,ex=prof(Sx,n,80,sx); ys,ey=prof(Sy,n,60,sy)
    r=shot(c,S,xs,ys,n)
    if r[4]:
        O.append((n,xs,ys,sx,sy,Sx,Sy)+r)
        if len(O)<=3: print(n,round(Sx),round(Sy),'aim',info4(r[4])[1:3],flush=True)
        bx-=(ty-r[2])/.0002*.15; by-=(tp-r[3])/-.00017*-.15 if 0 else -(tp-r[3])/.00017*.15
c.e.close(); R=prun([o[-1] for o in O],n=1); L=sorted([(z['score'],sm_,o) for z,o in zip(R,O) for sm_ in [[c_ for c_,u in zip(z['clr'],z['tot']) if u>0]]],key=lambda v:-v[0]); pickle.dump(L,open(tag+'_fb.p','wb'))
print(len(L)); [print(l[0],l[1],'n',l[2][0],'T',l[2][7],'S',round(l[2][5]),round(l[2][6]),'aim',info4(l[2][-1])[1:3],'peak',max(map(abs,l[2][1]))) for l in L[:6]]
