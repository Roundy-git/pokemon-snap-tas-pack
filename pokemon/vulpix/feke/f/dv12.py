import sys
s=open('/srv/v/dv10.py').read(); i=s.index('print(note); last'); s=s[:i].replace("ST[len(g.inp)]=(n,round(g.last,3))","cc=cart(g.e); ST[len(g.inp)]=(n,round(g.last,3)); EY[len(g.inp)]=(cc['blk']+cc['m'],cc['eye'],cc['at'],cc['lat'],g.z.blk+g.z.m,u_(b),x,y)").replace("ST={}","ST={}; EY={}; u_=bits"); exec(s)
p=None
for q in range(1536,1560):
    if q in EY:
        E=EY[q]; print(q,T.get(LOG[q][0]),ST[q],'%.6f d %.6f'%(E[0],E[0]-(p or E[0])),['%.2f'%x for x in E[1]],['%.2f'%(E[2][j]-E[1][j]) for j in range(3)],E[3:]); p=E[0]
print([ (k,hex(u[0]),u[1],u[2]) for k,u in enumerate(L) if 380<k<400])
