from aim import *
# fine search of single frames; args secs seed out then file:T ...
secs,seed,out=float(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; ps={}
for a in sys.argv[4:]:
    f,T=a.split(':'); ps.update({(f,k):p for k,p in pickle.load(open(f+'.ph','rb')).items() if k[0]==int(T)})
rng=np.random.default_rng(seed); t=time.time(); A={k:[] for k in ps}; r=0
def val(z): 
    k=int(np.argmax(z['clr'])); s=z['score']; return s
while time.time()-t<secs:
    J=[]
    for k in ps:
        B=sorted(A[k],key=lambda b:-(b[0]+.3*b[1]))[:40]
        for i in range(150//len(ps)):
            if not B or rng.random()<.25: q=(2.86+rng.normal()*.03,-.186+rng.normal()*.008)
            else: b=B[min(len(B)-1,int(rng.exponential(8)))]; g=10**(-2.2*rng.random()); q=(b[2]+rng.normal()*.02*g,b[3]+rng.normal()*.01*g)
            J.append((k,q))
    R=prun([reaim(ps[k],*q) for k,q in J],n=1)
    for (k,q),z in zip(J,R): A[k].append((z['score'],sm(z),*q,[c for c,u in zip(z['clr'],z['tot']) if u>0],[u for u in z['tot'] if u>0]))
    r+=1
pickle.dump(A,open(out,'wb'))
for k in A: B=sorted(A[k],key=lambda b:-b[0]); print(k,r,len(B),[(b[0],round(b[2],4),round(b[3],4),b[4],b[5]) for b in B[:3]])
