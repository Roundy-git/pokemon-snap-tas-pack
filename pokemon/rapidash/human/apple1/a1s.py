import pickle,glob,collections
R=collections.defaultdict(collections.Counter)
for f in glob.glob('/tmp/r/a1r_*.p'):
    for c,s in pickle.load(open(f,'rb'))[0]: R[c][s]+=1
for c in R: n=sum(R[c].values()); print(c,n,'59: %.2f 60: %.2f 61: %.2f later %.2f lost %.2f'%(R[c][59]/n,R[c][60]/n,R[c][61]/n,sum(v for k,v in R[c].items() if k>61)/n,R[c][0]/n),'chance x run %.3f'%((R[c][59]*8+R[c][60]*6+R[c][61]*2)/24/n))
