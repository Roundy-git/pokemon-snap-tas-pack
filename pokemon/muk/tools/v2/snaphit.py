from traj import *
import re
t0=__import__('time').time()
for l in open('spots.txt').read().split('cave 1 joint 1')[1].split('cave 1 joint 2')[0].splitlines()[1:]:
    m=re.search(r'err ([\d.]+) .*par ([\d.]+) jump \[(.*?)\] at \[(.*?)\]',l); er,p=float(m[1]),1+float(m[2]); J=np.array(list(map(float,m[3].split(',')))); A=np.array(list(map(float,m[4].split(','))))+[500,0,4000]
    if not (1.15<p<1.42 and er>50): continue
    A[1]+=100
    for nm,tg in (('G1',(850,1120,-200)),('G2',(780,1120,1440)),('G2 now',(857,1120,1409))):
        best=(9e9,)
        for f in (.25,.4,.6,.8,1.):
            for th in np.arange(-.5,1.3,.15):
                for ya in np.arange(1.2,3.6,.12):
                    v=[50*math.cos(th)*math.sin(ya)+f*J[0],50*math.sin(th)+f*J[1],50*math.cos(th)*math.cos(ya)+f*J[2]]
                    r,mi,at=hit(A,v,tg,100)
                    if mi<best[0]: best=(mi,f,round(float(th),2),round(float(ya),2),r)
        print('p%.3f'%p,'snap %d'%er,nm,'closest miss %d'%best[0],best[1:],flush=True)
print(__import__('time').time()-t0)
