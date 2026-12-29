from dr import *
print({a:(KEY[x],KEY[y]) for a,(x,y) in RG.items()},[ (x[0].shape) for x in HD[KEY[5]][0]], T.shape)
for i in(0,20,40,60): m=keep[i]; print(KEY[i],m.reshape(-1,3).min(0).round(),m.reshape(-1,3).max(0).round())
rng=np.random.default_rng(1); P=[];Q=[]
E0,y0,p0=look(B)
for _ in range(120):
    d=rng.uniform(220,350); y=y0+rng.normal()*.1; pit=p0+rng.normal()*.05
    D=(E0[0]+d*math.sin(y),-188.4,E0[2]+d*math.cos(y),rng.uniform(0,6.28)); a=int(rng.integers(5,60)); b=int(rng.integers(0,len(KEY))); fy=rng.uniform(0,6.28)
    P.append(photo(E0,y,pit,D,fy,a,b)); Q.append(sc(E0,y,pit,D,fy,a,b))
R=prun(P,n=3); bad=0
for q,r in zip(Q,R):
    w=q[2]; g=[r['wide'][0],0,r['px'][0],r['clr'][0],0,r['wide'][1],0,r['px'][1],r['clr'][1]]
    if abs(w[3]-g[3])>2 or abs(w[8]-g[8])>2 or q[1]!=r['score'] and q[1]: bad+=1; bad<25 and print(q[1],r['score'],w,g)
print('bad',bad)
