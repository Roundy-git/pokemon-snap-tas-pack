from ev import *; import time,sys
I=pickle.load(open('/tmp/w/stN.idx','rb')); a0,a1,st=map(int,sys.argv[1:4]); btn=int(sys.argv[4]) if len(sys.argv)>4 else 256; t0=time.time(); A=[]
for x in range(a0,a1,st):
    A.append(dict(tag='n%d_%d'%(btn,x),hold=0,load='stN.st',idx=[I[0],I[1]],lb=[[x,x+4,btn]],blkend=6))
R=many(A); out=[]
for x,a,(L,ev) in zip(range(a0,a1,st),A,R):
    b,r=summ(L,ev)
    if 5 not in b: print(a['tag'],b); continue
    o=max(best(r,b[5][0],620,1090)); m=[y['mt'] for y in L if y['ls']>=x][0]
    out.append((x,m,b,r,o)); print(x,round(m,3),b[4],b[5],[(q[0],q[4]) for q in r if q[0]>2 and q[1]=='hid'],[round(q) for q in o],flush=True)
pickle.dump(out,open('/srv/lp/sw3_%d_%d.p'%(btn,a0),'wb')); print(round(time.time()-t0))
