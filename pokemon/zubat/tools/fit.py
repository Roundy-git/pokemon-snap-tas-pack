import pickle,numpy as np,math
L=pickle.load(open('cal.p','rb'))
T=np.array([x['T'] for x in L]); off=np.array([x['c'][1]-x['P'][1] for x in L])
best=None
for w in np.arange(1.45,1.55,.001):
    A=np.c_[np.ones(len(T)),np.sin(np.radians(w*T)),np.cos(np.radians(w*T))]; c,*_=np.linalg.lstsq(A,off,rcond=None); r=abs(A@c-off)
    if best is None or np.median(r)<best[0]: best=(np.median(r),w,c,r.max())
print('bob',best)
print('phase c',set((round(z[6])-2*x['T'])%64 for x in L for z in x['Z']))
n=0
for i in range(1,len(L)):
    a={o[0] for o in L[i-1]['I'][4]}
    for o in L[i]['I'][4]:
        if o[0] not in a and n<3:
            n+=1; S=[]
            for x in L[i-1:i+30]:
                q=[p for p in x['I'][4] if p[0]==o[0]]; S.append((x['T'],x['D'],q[0][1:] if q else None,[round(v,2) for v in x['c'][:3]],[round(v,2) for v in x['P']]))
            print('--'); [print(s) for s in S[:10]]; c=L[i-1]['c']; d=np.array(c[3:])-np.array(c[:3]); print('view',d/np.linalg.norm(d))
