import sys; tg,tt,y0,p0,N=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]); exec(open('s7.py').read().split("if __name__=='__main__':")[0].replace("tags=sys.argv[1:]; ","sys.argv=['x',''];").replace("sys.argv[1]='/srv/bz/j/p3N2.p'","sys.argv[1]='/srv/bz/j/p3N2.p'"))
ph=[q for q in pickle.load(open('/srv/bz/j/f1%s.p'%tg,'rb')) if q[0]==tt][0][1]; ph0=slot0(ph); E=photo_info(ph)['E']; r=np.random.default_rng(5); P=[(y0,p0)]; D={}; sg=.012
for g in range(4):
    X=[]
    for k in range(N): y,p=P[r.integers(len(P))]; X.append((y+sg*r.normal(),p+sg*r.normal()))
    for x,s in zip(X,prun([aim(ph0,E,*x) for x in X])): D[x]=(s['score'],s['clr'][1],s['clr'][0],s['tot'][0],s['pic'][0])
    top=sorted(D,key=D.get,reverse=True)[:12]; P=top; sg*=.45; print(g,[(D[x],round(x[0],4),round(x[1],4)) for x in top[:3]],flush=True)
pickle.dump((E,D),open('/tmp/w/s9%s.p'%tg,'wb')); v=max(D.values())[0]; print([(k,sum(q[0]==k for q in D.values())) for k in range(v,v-60,-10)])
