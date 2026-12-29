from al import *
k=int(sys.argv[1]); nm=sys.argv[2]; V=eval(sys.argv[3])[k::3]; e=open_('fi%d'%k); R=[]; t0=time.time()
for off,aim in V:
    if time.time()-t0>75: print('skip'); break
    L,P,ks=shoot(e,nm,off,1484,aim,1534); R.append((off,aim,L,P,view(P)[1:]))
e.close()
for r,o in zip(R,oracle.prun([r[3] for r in R],n=1)): print(r[0],r[1],'view %.4f %.4f'%r[4],o['score'],o['clr'][:4],o['ctr'][:3],flush=True)
pickle.dump(R,open('fin%d.p'%k,'wb'))
