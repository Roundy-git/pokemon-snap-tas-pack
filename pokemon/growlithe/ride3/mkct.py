import numpy as np,pickle,glob
A=np.fromfile('ct.bin','<f4').reshape(8,1411,3); LN=[140,36,24,40,90,120,90,55]
D={}
for f in glob.glob('coll_*.p'):
    for (a,t),v in pickle.load(open(f,'rb')).items():
        if a is not None and t>=0: D.setdefault(a,{}).setdefault(t,[]).extend(v)
for a,d in sorted(D.items()):
    T=sorted(d); V=np.array([max(set(d[t]),key=d[t].count) for t in T])
    if len(T)<6: continue
    x=np.arange(1411)/10
    for k in range(3): A[a,:,k]=np.interp(x,T,V[:,k])
    print(a,len(T),T[-1],'x',V[:,0].min(),V[:,0].max(),'y',V[:,1].min(),V[:,1].max(),'z',V[:,2].min(),V[:,2].max())
A.tofile('ct.bin')
