from take import *
st_,f=sys.argv[1:3]; d=pickle.load(open(f,'rb')); w=ldw('w_%s.p'%st_); L,zs=lst(w,d['acts'],d['S']); g=G('dv'); g.load(st_); z=cpw(w); i=0; c=0
F_=[k for k,_ in St._fields_]
def df(a,b):
    o=[]
    for k in F_:
        if k in('n',): continue
        x,y=getattr(a,k),getattr(b,k); 
        try: x=list(x);y=list(y)
        except TypeError: x=[x];y=[y]
        m=max(abs(p-q_) for p,q_ in zip(x,y))
        if m>1e-3: o.append((k,round(m,4)))
    return o
last=[]
while i<len(L) and c<25:
    n=g.step(bn(L[i][0]),L[i][1],L[i][2])
    for _ in range(n): wstep(z,*L[i])
    j=i; i+=n; D=df(z.c,g.z)
    if [k for k,_ in D]!=last: c+=1; last=[k for k,_ in D]; print(j,n,L[j],L[j-1],D[:9],'last',round(g.last,4))
g.e.close()
