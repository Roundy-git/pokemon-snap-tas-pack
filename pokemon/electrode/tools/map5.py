from ef import *
k=int(sys.argv[1]); random.seed(k)
def opt(m,ta,td,c=1.,n=700):
    b=None
    for i in range(n):
        if i<250 or b is None: w=(-1.455+random.gauss(0,.03),-.03+random.gauss(0,.04))
        else: s=10**random.uniform(-2,0); w=(b[2][0]+random.gauss(0,.01*s),b[2][1]+random.gauss(0,.02*s))
        r=f1((m,c,w[0],w[1],ta,td)); v=r[0]*.5+r[1]*.5
        if b is None or v>b[0]: b=(v,r[0],w)
    return b
if k==0:
    print('by D time (c=1, m free .614-.625)')
    for td in(131.2,132.,132.8,133.6,134.4,135.2,136.,136.8,137.6,138.4,139.2,140.): print(td,max((opt(m,222.4,td,n=350) for m in(.6145,.618,.625)),key=lambda x:x[0])[1:])
if k==1:
    print('by m');
    for m in np.arange(.606,.640,.002): print(round(m,3),max((opt(m,222.4,td,n=500) for td in(135.2,136.)),key=lambda x:x[0])[1:])
if k==2:
    print('by A time')
    for ta in np.arange(200,270,3.2): print(round(ta,1),max((opt(m,round(ta/.8)*.8,136.,n=350) for m in(.615,.618,.622)),key=lambda x:x[0])[1:])
if k==3:
    print('aim grid at m .6155 and .618, ta 222.4, td 136')
    for m in(.6155,.618):
        b=opt(m,222.4,136.,n=900); print(m,b)
        for p in np.arange(-.05,.051,.01): print(round(b[2][1]+p,3),[f1((m,1.,b[2][0]+d,b[2][1]+p,222.4,136.))[0] for d in np.arange(-.02,.0201,.004)])
