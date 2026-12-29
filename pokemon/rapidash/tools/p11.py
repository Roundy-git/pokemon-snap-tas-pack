from ph import *
import rs2
S=pickle.load(open('sn_Kc1_418.p','rb')); s=min(S,key=lambda s:abs(s['k']-int(sys.argv[1]))); J=[]
for fx in eval(sys.argv[2]):
    for la in eval(sys.argv[3]):
        for pp in eval(sys.argv[4]):
            q=np.zeros(25); q[0]=np.argmin(abs(rs2.PR-pp)); q[1]=la; z=dict(s); z['E']=rs2.eye(q)+np.array([0,s['E'][1]-rs2.eye([np.argmin(abs(rs2.PR-s['p'])),-1]+[0]*23)[1],0]); z['P']=[(u[0],u[1],u[2],fx[0],u[4]+fx[2],fx[1],u[6]) if u[0]==0x270 else u for u in s['P']]
            for a in range(-3,4):
                for pi in (.105,.125): J.append((fx,la,pp,z,-3.10+(la+1)*.09+.022*a,pi))
print(len(J),s['k'],[u for u in s['P']]); O=prun([rec(z,y,p,0xba30) for *_,z,y,p in J],n=3); R={}
for (f,l,pp,z,y,p),o in zip(J,O):
    k=(f,l,pp)
    if o['score']>R.get(k,(0,))[0]: R[k]=(o['score'],round(y,3),p,o['same'],o['clr'][:5],o['tot'][:5])
for k in sorted(R,key=lambda k:-R[k][0])[:14]: print(k,R[k])
