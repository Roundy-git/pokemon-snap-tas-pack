from p6 import *; import random
tag,seed,lim,Pe=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]); random.seed(seed); t=time.time()
c=C3(tag,GO); c.load(pickle.load(open('ph0.p','rb'))); 
for b in ('C_Left','C_Left'):
    for i in range(17): c.step(b if i<2 else '',raw=True)
S=c.save('a'); best=[]; nt=0
while time.time()-t<lim and not(len(sys.argv)>5 and nt>=int(sys.argv[5])):
    c.load(S); nt+=1; off=0; f=random.choice((0,.02,.05,.1)); look=c.look; c.look=lambda:None
    while c.p()<Pe:
        if off>0: off-=1; c.step(raw=True)
        elif random.random()<f: off=random.randint(1,12)
        else: c.step('R',raw=True)
    c.look=look; c.st={}; c.pv={}; c.DV={}; c.DS={}; c.ref={}; c.look(); q=c.pose(3); d=math.hypot(q[0]+200,q[1]-2900); s=tot(c)-d*.3; best.append(s)
    if s>=max(best): pickle.dump(c.save('x%d'%nt),open('%s_%d.p'%(tag,nt),'wb')); print(nt,round(s),'F1 %.0f F2 %.0f'%(F1(*c.pose(1)[:2]),F2(*c.pose(2)[:2])),'G3 d %.0f'%d,info(c),'%.0fs'%(time.time()-t),flush=True)
print('tries',nt); c.e.close()
