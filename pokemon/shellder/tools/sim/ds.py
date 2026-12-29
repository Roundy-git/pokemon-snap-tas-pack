# score as a function of extra start delay
src=open('/tmp/sh/s/ev.py').read().split("if __name__=='__main__':\n    X=[]")[0]; exec(src.replace("sys.argv; os","sys.argv; os"))
def f(a):
    r,d=a; r=dict(r); E=list(r['E']); s=max(-1,min(1,(E[1]-100)/15)); ph=(r['T']-T00)*2*pi/240+PH; E[1]=100+15*math.sin(ph+d*2*pi/240); r['E']=E; r['at']=(int(r['at'])+d)%79; return round(ev((r,1.3,5))[0])
if __name__=='__main__':
    X=[]
    for g in B_[1:]: X+=pickle.load(open(g,'rb'))
    # bob phase: T1058 y108.8 falling .. T1106 91.2: y=100 at T1082 falling => phase pi
    T00=1082; PH=pi; D=list(range(-60,240,12)); 
    J=[(x[2][i],d) for x in X[:2] for i in (4,) for d in D]
    print([round(100+15*math.sin((r['T']-T00)*2*pi/240+PH),1) for r,_ in J[::len(D)]],[round(J[i][0]['E'][1],1) for i in range(0,len(J),len(D))])
    with mp.Pool(4) as p: R=p.map(f,J,1)
    for i,x in enumerate(X[:2]): print(x[0],x[2][4]['k'],list(zip(D,R[i*len(D):])))
