from ph import *
import rs2
S=pickle.load(open('sn_Kc1_418.p','rb')); s=min(S,key=lambda s:abs(s['k']-int(sys.argv[1]))); J=[]
PT=rs2.PATH
P={u[0]:u for u in s['P']}; ix=lambda i,u:int(np.argmin(np.hypot(PT[i][:,0]-u[3],PT[i][:,2]-u[5]))); b=[ix(0,P[0x6030]),ix(1,P[0x8d30]),ix(2,P[0xba30])]; print('base idx',b)
for (d1,d2,d3,dk) in eval(sys.argv[2]):
  for pp in eval(sys.argv[3]):
    q=np.zeros(25); q[0]=np.argmin(abs(rs2.PR-pp)); q[1]=-1; z=dict(s); z['E']=rs2.eye(q); g=lambda i,k,u,dt:(u[0],5,u[2]+dt,PT[i][k,0],PT[i][k,1],PT[i][k,2],PT[i][k,3])
    z['P']=[P[0x270],g(0,b[0]+d1,P[0x6030],(dk-d1)/2),g(1,b[1]+d2,P[0x8d30],(dk-d1)/2),g(2,b[2]+d3,P[0xba30],(dk-d3)/2)]
    for a in range(-3,4):
        for pi in (.105,.125): J.append(((d1,d2,d3,dk),pp,z,-3.10+.022*a,pi))
print(len(J)); O=prun([rec(z,y,p,0xba30) for *_,z,y,p in J],n=3); R={}
for (f,pp,z,y,p),o in zip(J,O):
    k=(f,pp)
    if o['score']>R.get(k,(0,))[0]: R[k]=(o['score'],round(y,3),p,o['same'],o['clr'][:5],o['tot'][:5])
for k in sorted(R,key=lambda k:-R[k][0])[:16]: print(k,R[k])
