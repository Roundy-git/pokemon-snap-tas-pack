from a3 import *
st,seed,out,mins=sys.argv[1],int(sys.argv[2]),sys.argv[3],float(sys.argv[4])
b,T_,p=pickle.load(open(st,'rb')); s=np.frombuffer(b,cr.SM).copy(); rate=1.; pool_=[]; t0=time.time(); g=0
if len(sys.argv)>5:
    for f in sys.argv[5:]: pool_+=pickle.load(open(f,'rb'))
while time.time()-t0<mins*60:
    # alternate: fresh starts, then deeper work on the leaders
    fresh=(g%3!=2) if not len(sys.argv)>5 else g%4==3
    L=distinct(sorted(pool_,key=lambda b:-b[0]),6)
    R=multi(s,T_,p,None if fresh else [x[1] for x in L],20 if fresh else 25,8,[150,120][g%2] if fresh else [30,60,90][g%3],seed*1000+g*10,rate); pool_+=[r for r in R if r[0]]; g+=1
    pool_.sort(key=lambda b:-b[0]); pool_=pool_[:60]; pickle.dump(pool_,open(out,'wb')); print('%.0fs'%(time.time()-t0),'fresh' if fresh else 'deep',[round(r[0]) for r in R],'top',[round(x[0]) for x in distinct(pool_,6)],flush=True)
