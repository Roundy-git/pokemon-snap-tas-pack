import pickle,numpy as np,math
q0,dq,R=pickle.load(open('rail.p','rb')); R=np.array(R); SP=[(4840,-3473),(4553,-3205),(4678,-3444),(4919,-2884)]
def pos(q,l): f=(q-q0)/dq; i=int(f); f-=i; a=R[i]*(1-f)+R[i+1]*f; return a[0]+(a[2]-a[0])*l,a[1]+(a[3]-a[1])*l
L=np.linspace(0,1,101)
def bd(s):  # last q where the cart can still be outside 1000 units, per side position
    o=[]
    for l in L:
        for q in np.arange(1.62,2.7,.001):
            x,z=pos(q,l)
            if math.hypot(x-s[0],z-s[1])<1000: o.append(q); break
        else: o.append(9)
    return np.array(o)
B=[bd(s) for s in SP]
for i,b in enumerate(B): print('S%d jump starts at q: left edge %.3f middle %.3f right edge %.3f'%(i+1,b[0],b[50],b[100]))
def mn(b,qt,lt):
    best=9e9
    for l,q in zip(L,b):
        if q>=qt: return 0
        for n in range(1,400):
            s=min(1,abs(l-lt)/(.005*n)); 
            if abs(l-lt)/(.005*n)>1: continue
            if .0015*n*(1+.25*math.sqrt(1-s*s))>=qt-q: best=min(best,n); break
    return best
print('fewest steps between jump start and photo, best route chosen separately for each Shellder; needed for 5910: S1 53 S2 108 S3 74')
for qt in (2.20,2.23,2.262,2.30,2.337):
    for lt in (0,.1): print('photo q',qt,'side',lt,{'S%d'%(i+1):mn(b,qt,lt) for i,b in enumerate(B)})
