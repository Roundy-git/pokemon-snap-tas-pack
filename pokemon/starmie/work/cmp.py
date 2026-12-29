from pth import *
import csv,pickle
L=[r for r in csv.reader(open('/srv/bz/w/log2.csv'))]
D=[]
for r in L:
    if len(r)<16: continue
    M=[]
    for s in r[15:]:
        q=s.split(); M.append(dict(id=int(q[0]),beh=int(q[1]),p=[float(x) for x in q[2:5]],yaw=float(q[5]),at=float(q[6]),pp=float(q[7]),st=q[8],fl=q[9]))
    D.append(dict(fr=int(r[0]),T=int(r[1]),blk=int(r[2]),m=float(r[3]),lat=float(r[4]),eye=[float(x) for x in r[5:8]],at=[float(x) for x in r[8:11]],phi=float(r[11]),cnt=int(r[12]),sp=float(r[13]),pend=int(r[14]),M=M))
pickle.dump(D,open('ref.p','wb'))
