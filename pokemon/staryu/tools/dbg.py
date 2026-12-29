from final2 import *
B=pickle.load(open('b5_1.p','rb')); x=[x for x in B if x[1]==5 and x[3]==(0,0,1)][0]
v=x[4]; E=x[5]; D=x[6]; print(x[0],[round(q) for q in E],[[round(D[4*i+k]-E[k]) for k in range(3)]+[round(D[4*i+3]%6.283,2)] for i in range(3)],'t',v[11:14],'view',v[6:8]); print(x[7])
ms=[(D[4*i],D[4*i+1],D[4*i+2],D[4*i+3],0,int(v[11+i])%94) for i in range(3)]
print(A.score(E,v[6],v[7],ms))
G=pickle.load(open('G_P3g14_0.0814.p','rb'))
for g in G[:2]:
    E,st_=g[13],g[14]; print(g[0],[round(q) for q in E],[[round(s[k]-E[k]) for k in range(3)]+[round(s[3]%6.283,2),round(s[5])] for s in st_],g[8]%6.283,g[9]); print(A.score(E,g[8],g[9],[s[:6] for s in st_]))
