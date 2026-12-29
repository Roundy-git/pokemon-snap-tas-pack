import pickle,numpy as np
M=[];s=[]
for i in(21,22,23,5,6):
    m,r,_=pickle.load(open(f'/tmp/w/lo_{i}.p','rb'))
    for a,b in zip(m,r):
        if abs(a[1]-25)<.05: M.append((a[0],a[2],a[3])); s.append(b['score'])
M=np.array(M);s=np.array(s);h=(s>=4060)*1.; print(len(M),h.mean())
for sa,sx in((.5,2),(1.,3),(1.5,5)):
    sp=sa*1.563; C=[]
    for x in np.arange(346,368,1.):
        for a in np.arange(18,46,.5):
            for b in np.arange(38.5,43,.25):
                w=np.exp(-((M[:,0]-x)/sx)**2/2-((M[:,1]-a)/sp)**2/2-((M[:,2]-b)/sp)**2/2)
                # low side outside samples = 0 hits: normalise by full kernel mass below 37.8
                from math import erf
                below=.5*(1+erf((37.8-b)/sp/2**.5)); C.append((w@h/w.sum()*(1-below),w.sum()**2/(w@w),x,a,b))
    C.sort(reverse=True); print('sigma deg',sa,'x',sx); print(*[tuple(round(float(v),3) for v in c) for c in C[:6]],sep='\n')
    for nm,q in(('yours',(353,20.5,40)),('new',(362,42,38.75)),('mid',(356,31,40))): print(nm,[round(float(c[0]),4) for c in C if c[2]==q[0] and c[3]==q[1] and c[4]==q[2]])
    L=[c for c in C if c[3]<27]; print('best left',[round(float(v),3) for v in L[0]])
    L=[c for c in C if 27<c[3]<37]; print('best mid',[round(float(v),3) for v in L[0]])
