import pickle,struct,numpy as np,math,sys
sys.argv=['x']
exec(open('/tmp/sp.py').read().split("if __name__")[0])
B4=blocks()[4]; bz=[f(B4+4+4*k) for k in range(3)]; b3=[f(blocks()[3]+4+4*k) for k in range(3)]
q=u(B4+0x1c); Z=[]
while u(q)!=0xffffffff:
    if u(q)==0x29: Z.append(([ (f(q+8+4*k)+bz[k]-b3[k])*100 for k in range(3)],u(q+0x2c),s(q+4)))
    q+=0x30
def dur(p): return struct.unpack('>f',r[o(p)+12:o(p)+16])[0]
L=pickle.load(open('/tmp/w/n3.cz','rb')); T=[(x['p'],x['P'],x['f']) for x in L if 3.90<=x['p']<3.98]
p=np.array([t[0] for t in T]); P=np.array([t[1] for t in T])
arc=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]
res=[]
for z,pa,b in Z:
    d=np.linalg.norm(P-np.array(z),axis=1); i=np.argmax(d<8000); w=(d[i-1]-8000)/(d[i-1]-d[i]); pp=p[i-1]+w*(p[i]-p[i-1]); X=P[i-1]+w*(P[i]-P[i-1]); aa=arc[i-1]+w*(arc[i]-arc[i-1])
    res.append((pp,aa,X,b,pa)); print('beh',b,hex(pa),'spawn',[round(v,1) for v in z],'p*',round(pp,5),'player',[round(float(v),1) for v in X],'arc',round(float(aa),1),'path dur',dur(pa),'updates',dur(pa)/.13333334, 'd-rate',(d[i-1]-d[i]))
print('gaps',res[2][1]-res[1][1],res[0][1]-res[1][1])
