from fin import *
m,k,sd,it=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
b,r=pickle.load(open('/srv/lp/s6/%s_%d.p'%(m,k),'rb')); rate=1/(b[6][0]-b[5][0]) if 6 in b else {'NF':1/806,'RF':1/270,'RS':1/336,'RB':1/450}[m]
p=optT(b,r,rate,lo=5.7,hi=5.95,it=it,seed=sd,proc=1)
print(m,k,sd,round(p[0][0]),max(x[2] for x in p),[round(v,3) for v in p[0][1]],p[0][4],flush=True); pickle.dump(p,open('/srv/lp/s6/fin_%s%d_%d.p'%(m,k,sd),'wb'))
