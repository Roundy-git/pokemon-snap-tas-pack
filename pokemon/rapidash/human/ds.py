from hm import *
f,k=sys.argv[1],int(sys.argv[2]); p,R=pickle.load(open('hm_%s.p'%f,'rb'))
for n,r in enumerate(R):
    s=[x for x in r['S'] if x['k']==k][0]; out=[]
    q=np.zeros(25); q[0]=(s['p']-.005)/.005; import rs2
    a=rs2.eye(q); q[1]=1; b_=rs2.eye(q); la=float(np.dot(s['E']-a,b_-a)/np.dot(b_-a,b_-a))
    for m in (P1,P2,P3):
        u=[v for v in s['P'] if v[0]==m][0]; b=math.atan2(u[3]-s['E'][0],u[5]-s['E'][2]); D=math.hypot(u[3]-s['E'][0],u[5]-s['E'][2]); J=[(b+y,q_) for y in np.arange(-.3,.31,.03) for q_ in (-.045,-.03,-.01)]
        O=prun([rec(s,y,q_,m) for y,q_ in J],n=4); i=max(range(len(J)),key=lambda i:O[i]['score']); o=O[i]; out.append((o['score'],o['same'],'%.3f %.3f'%(J[i][0]-b,J[i][1]),o['clr'][:5],round(D),round(b,2)))
    e=evs(r); print(n,e['p1'][-1:],e['p3'],e['p2'],'p%.4f lat%.3f'%(s['p'],.5-.5*la)); [print('   ',x) for x in out]
