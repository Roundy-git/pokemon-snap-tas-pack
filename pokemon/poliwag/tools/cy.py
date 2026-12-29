from win import *
r=math.radians
MM=(2548.86,-3658.8); A,B=3.16,.03
def f(a):
    l,Q,cy=a; X,Z=pos(Q,l); b=(0,)
    m=[(2,55.6,MM[0],12.,MM[1],1.38),(0,49.3,2547,0,-3731,A),(0,47.6,3047.4,0,-3743.7,B),(0,40.2,2848.9,0,-3982.1,cy)]
    b=sv.opt((X,109.4,Z),m,y=1.80,p=.54,w=.12,n=4); return a,b
if __name__=='__main__':
    G=[(l,Q,c*.5236) for l in (.43,.46,.49) for Q in (.404,.407,.410,.413,.416) for c in range(12)]
    with mp.Pool(4) as p: R=p.map(f,G,1)
    R.sort(key=lambda a:-a[1][0])
    for l in (.43,.46,.49):
        for a,b in [x for x in R if x[0][0]==l][:4]: print(a[0],a[1],round(a[2],2),round(b[0]),[round(v,3) for v in b[1:3]],b[3])
    for Q in (.404,.407,.410,.413,.416): print(Q,[(c,round(max(b[0] for a,b in R if a[0]==.46 and a[1]==Q and abs(a[2]-c*.5236)<.01))) for c in range(12)])
