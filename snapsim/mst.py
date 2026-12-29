from lib import *
sg=[];ps=[]
for D in ['gr1','gx0','gx1','gx2','gx3']:
  for i in range(8):
    try: R=open(f'/srv/bz/w/{D}/ph','rb').read()[0x3a0*i:0x3a0*(i+1)]; x=extract(open(f'/srv/bz/w/{D}/{i}.ram','rb').read())
    except Exception: continue
    e,a,l,b,lk=view_of(R); M=mons_of(R); s,m=compose(l,b,M,e); g=[q for q in segs(x) if q[0]>=0]
    for k,q in enumerate(g):
        P=part(x,q[1],q[2]); A=place(s['parts'][k+1],M[k]['pos'],M[k]['yaw'])
        if P['mats'].shape!=A.shape or not len(A): continue
        d=(P['mats']-A).reshape(-1,4,4)
        if abs(d[:,:3]).max()>200: print('big',D,i,k); continue
        sg.append(d[:,:3,:3].ravel()); ps.append(d[:,3,:3]); 
r=np.concatenate(sg);q=np.concatenate(ps); print('rot mean',r.mean(),'sd',r.std(),'pos mean',q.mean(0)/65536,'sd',q.std(0)/65536,len(q))
