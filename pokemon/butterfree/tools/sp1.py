import pickle,time,os,sys; from opt import *
pop=pickle.load(open('o1.p','rb'))[:240]; ph=[photo(p[1]) for p in pop]
t=time.time(); r=oracle.prun(ph); a=time.time()-t
os.environ['ARP_SKIP']='1'; t=time.time(); r2=oracle.prun(ph); b=time.time()-t
print(a,b,sum(x['score']!=y['score'] for x,y in zip(r,r2)),[x['score'] for x in r2[:4]])
