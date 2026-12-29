from pg import *
e=Biz('c1',secs=75); t0=time.time()
def run(plan,N):
    e.load('/srv/bz/w/p590.State'); e.c={}; R=[]
    for i in range(N):
        b=[k for k,a in plan if a<=i<a+3]; e.step(' '.join(b)); R.append((tick(e),cam(e)[0][2],round(view(e)[0],3),round(view(e)[1],3)))
    return R
for nm,pl in {'R6':[('C_Right',6)],'R8,R20':[('C_Right',8),('C_Right',20)],'mashR':[('C_Right',6+6*k) for k in range(14)],'mashRL':[(('C_Right','C_Left')[k%2],8+18*k) for k in range(8)]}.items():
    r=run(pl,160); print(nm,round(time.time()-t0)); print(' '.join('%d:%.1f/%.2f'%(q[0],q[1],q[2]) for q in r[::1 if nm in('mashR','R6') else 4]))
e.close()
