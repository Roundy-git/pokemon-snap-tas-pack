from ora import *
s,v=pickle.load(open('res1.p','rb'))[0]
ps=[];k=[]
for a in (0,1,2):
    for t in (15,30,45,56):
        if a<2 and t>55: t=54
        w=v.copy(); w[8]=t; p=photo(w,a)
        # aim at it
        m=M[(a,float(t))][0]; c=m.reshape(-1,3).mean(0); tgt=np.array([w[6]-O[0],12,w[7]-O[2]])+[0,c[1],0]; E=np.array(struct.unpack('>3f',p[8:20])); d=tgt-E; d=d/np.linalg.norm(d)*20; ps.append(oracle.setf(p,20,*(E+d))); k.append((a,t))
for x,r in zip(k,oracle.prun(ps)): print(x,r['score'],r['same'],(r['score']-r['same'])/2,r['clr'][:4],r['tot'][:4])
