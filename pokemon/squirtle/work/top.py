from evq import *
w=ldb(open('st/%s.wb'%sys.argv[1],'rb').read()); w.nrand=0; w.near=1e9; w.step=0; P=sorted(glob.glob(sys.argv[2]+'/*.p'),reverse=True); print(len(P),[f.split('/')[-1][:5] for f in P[:20]])
for f in P[:int(sys.argv[3])]: q=pickle.load(open(f,'rb')); z=fin(w,q[1],q[2]); b=shot(z); print(q[0],b[0],'n',len(q[1]),'T',q[2],'step',z.step,'nr',z.nrand,sd(b[3]),dsc(z)); print('   ',q[1])
