import sys; sys.argv=['x','0','0','/tmp/w/op1_11.p']
import os; os.environ['ARP_SKIP']='1'
import pickle; from op import *
b=pickle.load(open('/tmp/w/op1_11.p','rb'))[0][2]; j=[None]*14
J=[2.58,0.,114.88,m0[1],m0[3],m0[4],s0[1],s0[3],s0[4],yaw0,pit0,m0[0],s0[0],(6<<13)]
k=np.argmin(np.hypot(l[:,0]-52.871,l[:,1]+20.258)); J[0]=float(l[k,2])
G=[];K=[]
def add(n,v,base,i,val): g=list(base); g[i]=val; G.append(mk(g)); K.append((n,round(v,2)))
for n,base in(('J',J),('B',b)):
    for v in np.arange(0,6.28,.2618): add(n+' back yaw',v,base,8,v)
    for v in np.arange(0,50,3): add(n+' back anim t',v,base,12,v)
    for v in np.arange(-60,61,15): add(n+' back x',v,base,6,base[6]+v); add(n+' back z',v,base,7,base[7]+v)
    for v in np.arange(-3.,3.2,.52): add(n+' main yaw+',v,base,5,base[5]+v)
    for v in np.arange(-.02,.021,.005): add(n+' cart q',v,base,0,base[0]+v)
    for v in np.arange(20,50,2.): add(n+' main t',v,base,11,v)
R=prun(G); o={}
for k,r in zip(K,R): o.setdefault(k[0],[]).append((k[1],r['score'],r['same'],r['tot'][2],r['clr'][2]))
for k in o: print(k,' '.join('%s:%d/%d(%d,%d)'%q for q in o[k]))
print(b); print(J)
