from win import *
r=math.radians
S={'70_1351':(1392,2549,-3659,79,181,2),'52_1346':(1391,2556,-3673,31,137,45),'52_1347':(1392,2541,-3663,31,137,24),'70far':(1392,2593,-3725,79,181,2),'92_54':(1393,2630,-3696,74,120,49)}
def f(a):
    n,Tp,l,c=a; TL,x,z,M_,A,B=S[n]; return a,bestT(TL,x,z,[r(M_),r(A),r(B),r(c)],Qs=np.arange(.394,.424,.003),Ts=(Tp,),l=l)
if __name__=='__main__':
    G=[(n,Tp,l,c) for n in S for Tp in (1534,1536) for l in (.40,.46,.52,.58) for c in (0,120,240)]
    with mp.Pool(4) as p: R=p.map(f,G,1)
    R.sort(key=lambda a:-a[1][0])
    for n in S:
        for a,b in [x for x in R if x[0][0]==n][:5]: print(a,round(b[0]),b[2:])
