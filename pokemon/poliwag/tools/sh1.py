from sh import *
import oracle
k=int(sys.argv[1]); nm=sys.argv[2]; V=eval(sys.argv[3])[k::3]; e=open_('sh%d'%k); t0=time.time(); R=[]
for off,TZ,aim,TS in V:
    L,P,ks=shoot(e,nm,off,TZ,aim,TS)
    if P is None: print(off,TS,'no photo'); continue
    f=struct.unpack('>6f',P[8:32]) ; R.append(((off,TZ,aim,TS),L,P,ks))
e.close()
for (v,L,P,ks),r in zip(R,oracle.prun([r[2] for r in R],n=1)):
    n=sum(1 for a in L); w=[x for x in [struct.unpack('>I5f',P[0x20+24*i:0x38+24*i])[:2] for i in range(12)] if x[0]!=0xfff80000]
    print(v,'slot',ks,r['score'],r['same'],r['clr'][:5],r['tot'][:5],[hex(a) for a,_ in w],[round(b,1) for _,b in w],'len',n,round(time.time()-t0),flush=True)
pickle.dump([(a,L,P,ks) for a,L,P,ks in R],open('sh1_%d.p'%k,'wb'))
