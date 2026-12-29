import sys,pickle; sys.path.insert(0,'/srv/bz'); import tr
Q=pickle.load(open('full_in.p','rb')); E=pickle.load(open('end_log.p','rb')); E2=pickle.load(open('end_log2.p','rb'))[:480]
A=[(b,int(x),int(y)) for b,x,y in Q+E+E2]; print(len(Q),len(A)); tr.make_bk2('/tmp/w/bz/Kakuna4730.bk2',A)
r=A[2057:len(Q)]; print('peak stick',max(abs(a[1]) for a in r),max(abs(a[2]) for a in r),'max change',max(abs(a[1]-b[1]) for a,b in zip(r,r[1:])),max(abs(a[2]-b[2]) for a,b in zip(r,r[1:])))
i=next(i for i in range(2500,len(Q)) if 'A' in A[i][0]); z=next(i for i in range(2057,len(Q)) if 'Z' in A[i][0]); rr=max(i for i in range(len(Q)) if 'R' in A[i][0].split()); print('shutter',i,'zoom',z,'R last',rr)
