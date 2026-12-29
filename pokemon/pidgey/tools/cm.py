from pg import *
e=Biz('c1',secs=75); t0=time.time(); e.load('/srv/bz/w/p590.State'); e.c={}
def run(plan,N,every=1):
    e.load('/srv/bz/w/p590.State'); e.c={}; R=[]
    for i in range(N):
        b=[k for k,a,z in plan if a<=i<z]; e.step(' '.join(b)); R.append((tick(e),cam(e)[0][2],round(view(e)[0],2)))
    return R
base=run([],120)
print('base',[(r[0],round(r[1]),r[2]) for r in base[::10]])
for nm,pl in {'CR@2':[('C_Right',2,5)],'CR@12':[('C_Right',12,15)],'CD@12':[('C_Down',12,15)],'CR@12 CR@60':[('C_Right',12,15),('C_Right',60,63)],'CR12,CR30':[('C_Right',12,15),('C_Right',30,33)],'Z12':[('Z',12,120)]}.items():
    r=run(pl,120); print(nm,[(q[0],round(q[1]),q[2]) for q in r[::8]],round(time.time()-t0))
e.shot('/srv/bz/w/cm.png'); e.close()
