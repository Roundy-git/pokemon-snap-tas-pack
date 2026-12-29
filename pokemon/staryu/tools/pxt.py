from final1 import *
E=(0,0,0); r=[]
for t in range(0,93,3):
    a=[]
    for d,h in ((330,0),(500,-130)):
        m=(0,h,d,math.pi,0,t); b=max((A.score(E,0.,p,[m]) for p in np.arange(-.1,.75,.05)),key=lambda q:q[2][0][3]); a.append(int(b[2][0][3]))
    r.append((t,a[0],a[1],round(CYT[t])))
print(r)
