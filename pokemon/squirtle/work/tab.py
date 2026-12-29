import pickle,numpy as np
R={k:pickle.load(open('sw_%s.p'%k,'rb')) for k in 'nr'}; T={}
for k in 'nr':
    H={}
    for r in R[k]:
        for m in r[6]: H.setdefault(m['o']&0xfffff,{})[r[1]]=(m['x'],m['y'],m['z'],m['yaw'],m['at'],m['hid'],m['pd'],m['cx'],m['loc'],m['tg'],m['tan'],m['ma'],r[4])
    for o,h in H.items():
        t=[x for x in sorted(h) if not h[x][5]]; b=[x for x in sorted(h) if h[x][5]]
        t0=t[0] if t else None; T[k,o]={x-t0:h[x] for x in t}; print(k,hex(o),'spawn step',t0,'last',t[-1],'pd before',[round(h[x][6],1) for x in b[-2:]],[round(h[x][6],1) for x in t[:2]],'missing',t[-1]-t[0]+1-len(t),'tg',{hex(h[x][9]):0 for x in t},'cxoff',[round(a-b_,2) for a,b_ in zip(h[t[5]][7],h[t[5]][8])])
for o in sorted({q[1] for q in T}):
    a,b=T['n',o],T['r',o]; c=[i for i in a if i in b]; d=[max(abs(a[i][j]-b[i][j]) for j in(0,2)) for i in c]; dy=[abs(a[i][1]-b[i][1]) for i in c]; print(hex(o),len(c),'max diff',max(d),max(dy),'idx',c[int(np.argmax(d))]); print([(i,round(a[i][0]),round(a[i][1]),round(a[i][2]),round(a[i][3],2)) for i in (0,1,2,3,100,200,400,600,800) if i in a])
pickle.dump(T,open('swt.p','wb'))
