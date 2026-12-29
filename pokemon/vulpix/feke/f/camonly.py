import sys; KK=int(sys.argv[1]); sys.argv=['x','1','1','L','1']; exec(open('/srv/v/wrfit.py').read().split("if __name__=='__main__':\n    end")[0]); from search import best_aim
F=[]
for f in range(1,5): F+=pickle.load(open(f'wrfit2_{f}.p','rb'))
F.sort(key=lambda q:-q[0]); c=F[KK][1]; s,m=build(c); E=np.load('/tmp/road3.npy'); d=((E[:,:3]-np.array(c['eye']))**2).sum(1); o=[i for i in np.argsort(d) if d[i]<70**2][:150]; B=(0,)
DM=min(300,min(math.dist((c["eye"][0],c["eye"][2]),p) for p in c["p"][:2])); base=obj(c,s,m)[1].total; t=time.time(); n=0
for i in o:
    if time.time()-t>75: break
    e=E[i][:3]
    if min(math.dist((e[0],e[2]),p) for p in c["p"][:2])<DM: continue
    n+=1; b=best_aim(s,m,e); 
    if b[0]>B[0]: B=(b[0],round(d[i]**.5))
print(KK,'fit',base,'camera only best',B,'spots',n)
