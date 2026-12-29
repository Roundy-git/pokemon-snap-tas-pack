from ft import *; sys.path.insert(0,'/tmp/w/emu')
from oracle import prun
# args tag n seed secs src targets(y:p,y:p) Sx0 Sy0 : land real photos on given aims
tag,n,seed,secs,src=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),sys.argv[5]; TG=[tuple(map(float,v.split(':'))) for v in sys.argv[6].split(',')]; rng=random.Random(seed); t=time.time()
c=C3(tag,{1:(930,-220,260),2:(800,1380,75),3:(-150,2955,50,-.3,.55)}); S=pickle.load(open(src+'.p','rb')); O=[]; sx=rng.choice((10,11,12)); sy=rng.choice((2,3,4)); D=[]
bx,by=float(sys.argv[7]),float(sys.argv[8]); K=[(bx,by,float(sys.argv[9]),float(sys.argv[10]))]; j=0
while time.time()-t<secs:
    ty,tp=TG[j%len(TG)]; ty+=rng.gauss(0,.0007); tp+=rng.gauss(0,.0004); j+=1
    # from the nearest known shot, by the measured rates
    a=min(K,key=lambda k:abs(k[2]-ty)+2*abs(k[3]-tp)); Sx=a[0]-(ty-a[2])/.00021; Sy=a[1]+(tp-a[3])/.00017
    xs,ex=prof(Sx,n,80,sx); ys,ey=prof(Sy,n,60,sy); r=shot(c,S,xs,ys,n)
    if r[4]:
        y,p_=info4(r[4])[1:3]; K.append((Sx,Sy,y,p_)); D.append((abs(y-ty),abs(p_-tp))); O.append((n,xs,ys,sx,sy,Sx,Sy)+r)
c.e.close(); D=D[4:]; print('aim error',round(sum(d[0] for d in D)/len(D),5),round(sum(d[1] for d in D)/len(D),5)); R=prun([o[-1] for o in O],n=1); L=sorted([(z['score'],[c_ for c_,u in zip(z['clr'],z['tot']) if u>0],o) for z,o in zip(R,O)],key=lambda v:-v[0]); pickle.dump(L,open(tag+'_fb.p','wb'))
print(len(L)); [print(l[0],l[1],'n',l[2][0],'T',l[2][7],'S',round(l[2][5]),round(l[2][6]),'aim',info4(l[2][-1])[1:3],'peak',max(map(abs,l[2][1]))) for l in L[:5]]
