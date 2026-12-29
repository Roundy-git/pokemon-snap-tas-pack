from ks import *; from oracle import *
K=['rise','fall','hang']; P=[];
for k in K: P+=[photo(3,q) for q in pickle.load(open('rob_%s_0.004.p'%k,'rb'))[1][:600]]
r=prun(P,n=3); S=np.array([a['score'] for a in r]).reshape(3,-1); np.save('robs.npy',S)
for k,s in zip(K,S): print(k,'median',np.median(s),'best',s.max(),{t:round(100*(s>=t).mean(),1) for t in(4500,4570,4600,4610,4620,4650,4700)})
