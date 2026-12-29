import pickle,sys,numpy as np; from gdg import *
R,P,Q=pickle.load(open('/tmp/w/rmu.p','rb')); G=None
for p,(f,s) in zip(P,Q):
    if abs(getpk(p,0)[0]-12.3)<.05: base=p; break
_,L,_=pickle.load(open('/tmp/w/re_y33.p','rb')); ey={l[0]:l[3] for l in L}
jobs=[];ph=[]
for off in range(-5,9):
    a,b=ey[341+off],ey[342+off]; E=[a[i]*.6+b[i]*.4 for i in range(3)] if off else struct.unpack('>3f',base[8:20])
    if off==0: print(E,a,b)
    yc=-3.0725+.0026*off
    for y in np.arange(-.009,.0091,.002):
        for q in np.arange(.255,.2851,.003):
            Y=yc+y; at=(E[0]+20*math.cos(q)*math.sin(Y),E[1]+20*math.sin(q),E[2]+20*math.cos(q)*math.cos(Y)); jobs.append((off,round(Y,4),round(q,3))); ph.append(setf(base,8,*E,*at))
o=prun(ph); D={}
for j,x in zip(jobs,o): D.setdefault(j[0],[]).append((x['score'],j[1],j[2]))
for k,v in D.items(): v.sort(reverse=True); print(k,[sum(z[0]>=T for z in v) for T in(5930,5950,5960,5970,5980)],len(v),v[:4])
