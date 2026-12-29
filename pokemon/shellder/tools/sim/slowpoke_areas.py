from stuck import *; from collections import deque
s=20; ok={}
def g(i,j):
    if (i,j) not in ok: ok[i,j]=not(3000<=i*s<=7600 and -7000<=j*s<=-600) and False or (3000<=i*s<=7600 and -7000<=j*s<=-600 and not bad(i*s,j*s))
    return ok[i,j]
def fill(p):
    q=deque([(round(p[0]/s),round(p[1]/s))]); S=set(q)
    if not g(*q[0]): print('start blocked',p)
    while q:
        a,b=q.popleft()
        for c in((a+1,b),(a-1,b),(a,b+1),(a,b-1)):
            if c not in S and g(*c): S.add(c); q.append(c)
    return S
A=fill((4778,-3860)); B=fill((5560,-1544)); print(len(A),len(B),'connected',bool(A&B)); 
if not A&B: print('gap',min((math.hypot(a[0]-b[0],a[1]-b[1])*s,(a[0]*s,a[1]*s),(b[0]*s,b[1]*s)) for a in list(A) for b in list(B)[::7]))
for n,S in(('left area',A),('right area',B)): print(n,'x',min(a[0] for a in S)*s,max(a[0] for a in S)*s,'z',min(a[1] for a in S)*s,max(a[1] for a in S)*s)
