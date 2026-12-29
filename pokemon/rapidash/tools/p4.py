from ph import *
import rs2,glob
AN={0x2da0:0,0x18f0:1,0x22e0:2,0x53e0:3,0x6930:4,0x3810:5}
F={}
for g in glob.glob('f1_*,*.p'): F.update(pickle.load(open(g,'rb')))
s0=pickle.load(open(sys.argv[1],'rb')); s=min(s0,key=lambda s:abs(s['k']-int(sys.argv[2]))); J=[]
ns=eval(sys.argv[3]); lats=eval(sys.argv[4]); ps=eval(sys.argv[5])
P={q[0]:q for q in s['P']}; m=P[0xba30]
for n in ns:
    t=[t for t in F[n] if t[0]==s['k']][0]
    for pr_ in ps:
        for la in lats:
            q=np.zeros(25); q[0]=np.argmin(abs(rs2.PR-pr_)); q[1]=la; z=dict(s); z['E']=rs2.eye(q); z['P']=[(0x270,AN[t[1]],t[2],t[3],t[4],t[5],t[6]) if u[0]==0x270 else u for u in s['P']]
            c=math.atan2(m[3]-z['E'][0],m[5]-z['E'][2])
            for a in range(-4,4): J.append((n,pr_,la,z,c+.035*a-.0,.13))
print(len(J),s['k']); O=prun([rec(z,y,p,0xba30) for n,_,_,z,y,p in J],n=3); R={}
for (n,pr_,la,z,y,p),o in zip(J,O):
    if o['score']>R.get((n,pr_,la),(0,))[0]: R[n,pr_,la]=(o['score'],round(y,3),round(p,3),o['same'],o['clr'][:5],o['tot'][:5],z['E'].round().tolist())
for k in sorted(R,key=lambda k:-R[k][0])[:16]: print(k,R[k])
