from jg import *
I=icy(); I=I[1:] if len(I)==7076 else I
g=JG('cal',80); g.load('i3150'); it=None; tr=[]; J=[]
for n in range(3150,3260):
    b,x,y=I[n]; z0=cpy(g.z); g.step(b,x,y)
    q=g.items(); 
    if q: tr.append((n,g.T(),q[0]['st'],[round(v,1) for v in q[0]['p']]))
    j=[m for m in g.jm() if m[2].endswith(('921e0','8bf00'))]; J.append((n,g.T(),j and (j[0][2],[round(v) for v in j[0][4]])))
print(tr[::3],tr[-1]); k=[i for i in range(1,len(J)) if J[i][2] and J[i-1][2] and J[i][2][0]!=J[i-1][2][0]]; print([J[i] for i in k])
g.e.close()
