from raw import *; import glob
D=[(f,i,d) for f in sorted(glob.glob('/srv/bz/j/b10?.p')+glob.glob('/srv/bz/j/b6?.p')) for i,d in enumerate(pickle.load(open(f,'rb')))]; Q=[];P=[]; seen=set()
for n,(f,i,d) in enumerate(D):
    p=d[1]; E=p['E']; key=(round(E[0],2),round(p['yaw'],5),round(p['pit'],5))
    if key in seen or not ok(p): continue
    seen.add(key); cy=2.9189+.00117*(E[0]-4889.5)-.0004; X0=round((cy-p['yaw'])/U); Y0=round((-.0151-p['pit'])/W)
    for X in range(X0-2,X0+3):
        for Y in range(Y0-2,Y0+3): Q.append((n,X,Y)); P.append(cr(E,p['yaw']+X*U,p['pit']+Y*W))
print(len(P),flush=True); S=prun(P); H=[(s['score'],)+q for s,q in zip(S,Q) if s['score']>=4470]; print(len(H),max(s['score'] for s in S))
P=[];Q=[];FF=(-.21,-.16,-.11,-.06,-.03,.0,.03)
for r in H:
    p=D[r[1]][2][1]
    for f in FF: P.append(cr(p['E'],p['yaw']+(r[2]+f)*U,p['pit']+r[3]*W)); Q.append(r)
S=prun(P); G=[(sum(s['score']>=4470 for s,q in zip(S,Q) if q==r),D[r[1]][0][-6:],D[r[1]][1])+r[2:]+([s['score']-4400 for s,q in zip(S,Q) if q==r],) for r in H]; G.sort(reverse=True); [print(g) for g in G]
