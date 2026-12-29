from fast import *
P=pickle.load(open('o1.p','rb'))[0][1]
# sweep A's animation time: real vs fast
gs=[]
for a in(0,1):
    for t in range(0,100,8): h=dict(P); h['A']=(P['A'][0],0,a,t+.5); gs.append(h)
r=oracle.prun([photo(g) for g in gs])
print('real',[x['px'][0] for x in r]); print('fast',[int(fast(g)[2][0,2]) for g in gs])
E0=eye(P['s'],P['lat'])-O; c=PT['C'].at(P['C'][0])[0]-O; d=c-E0; L=np.linalg.norm(d); d/=L
v=TR.astype('f8'); e1=v[:,1]-v[:,0]; e2=v[:,2]-v[:,0]; p=np.cross(d,e2); de=(e1*p).sum(1); tv=E0-v[:,0]
with np.errstate(all='ignore'):
    u=(tv*p).sum(1)/de; q=np.cross(tv,e1); w=(q*d).sum(1)/de; tt=(q*e2).sum(1)/de
h=np.where((u>=-.05)&(w>=-.05)&(u+w<=1.05)&(tt>10)&(tt<L*1.5))[0]
print('C dist',L,'hits',[(int(i),round(tt[i]),int(TC[i]),hex(terr[1][i]),TR[i].round().tolist(),round(de[i])) for i in h][:8])
