# ct.py world pats seed secs tag [T] : tune complete rides with the real camera turn included
from tune import *; import tune as TU
wf,pat,seed,secs,TG=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4]),sys.argv[5]; T=float(sys.argv[6]) if len(sys.argv)>6 else 6; w=ldw(wf); w.nrand=0; bb=bytes(w); t0=time.time(); S=[]; seen=set()
TU.w=w; F=sorted(sum([glob.glob('/srv/v/pool/'+p) for p in pat.split(',')],[]),key=lambda f:-int(f.split('_')[-3]))[:160]
for f in F:
    o=pickle.load(open(f,'rb')); a=[tuple(x) for x in o[1]]; key=tuple((x[2]//6,x[3]//6) for x in a)
    if key in seen: continue
    seen.add(key); S.append((o,a))
S=S[seed%4::4]; C_=[]
for o,a in S:
    b=en(a,0,o[2],0,0,0,(-4,0,4,8,12,16)); 
    if b[0]: C_.append((b[0],a,b[2],b[5])); 
    if time.time()-t0>secs*.25: break
C_.sort(reverse=True); print(seed,'with camera',[(round(c[0]),c[3]) for c in C_[:6]],flush=True); k=seed*1000; best=0
while time.time()-t0<secs-40 and C_:
    i=min(len(C_)-1,int(rg.expovariate(.7))); c=C_[i]; k+=1; r=tune(bb,c[1],c[2],min(45,secs-(time.time()-t0)-3),k,random.choice([0,T,3*T])); C_[i]=(r[3],r[1],r[2],r[0]) if r[3]>=c[0] else c; C_.sort(reverse=True)
    pickle.dump((r[0],r[1],r[2],r[3]),open('/srv/v/pool/%s_%05d_%d_%d.p'%(TG,r[0],seed,k),'wb'))
    if r[3]>best: best=r[3]; TU.w=ldw(wf); TU.w.nrand=0; print('%4ds'%(time.time()-t0),round(c[0]),'->',round(r[3]),r[0],'photo',r[2],r[1],flush=True)
