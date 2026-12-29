from bm import *
P=sorted(glob.glob(sys.argv[1]+'/*.p'),reverse=True); D={}
for f in P: L=f.split('_')[-1][:-2]; D.setdefault(L,[]).append(int(f.split('/')[-1][:5]))
print(len(P),{l:v[:4] for l,v in sorted(D.items())})
for f in P[:int(sys.argv[2])]: q=pickle.load(open(f,'rb')); w=ldb(q[2]); print(q[0],q[3],'step',w.step,'nr',w.nrand,dsc(w)); print('  ',q[1])
