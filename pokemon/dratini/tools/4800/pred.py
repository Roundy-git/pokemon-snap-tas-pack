from dfs import *; import sys
s0=f(int(sys.argv[1],16))
for L in range(7614,7628):
    s,a=r(s0,100); s,b=r(s,100); s,y=r(s,360); o=[]
    for od in(0,1):
        q=spray(s,L,7668,[],od); q,c=r(q,100); q,d=r(q,360); o.append((c,d))
    print(L,a,b,y,o)
