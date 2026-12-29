# rate real groups at jump frames over a wide q range:  rw.py files...
from rate import *; import multiprocessing as mp
def go(a):
    nm,T,q0,ms,k=a; s,b=cam(ms,1.36,1.6,0,1,85.3,114.7,400,700); return s,nm,T,q0,k,b
def jobs(fs):
    J=[]
    for f in fs:
        for i,o in enumerate(pickle.load(open(f,'rb'))):
            for l in o['L']:
                if len(l['m'])<3: continue
                M=mm(l,AI); 
                if sum(m[3]==9 for m in M)<3: continue
                for k,m in enumerate(M):
                    if 98<=m[4]<=109: J.append((f[3:-2]+'_%d'%i,l['T'],l['q'][0],M,k)); break
    return J
if __name__=='__main__':
    for q in np.arange(1.2,1.71,.05): print('%.2f'%q,[round(a) for a in rail(q,0)+rail(q,1)],end=' ')
    J=jobs(sys.argv[1:]); print(len(J))
    with mp.Pool(4) as p: r=p.map(go,J,1)
    r.sort(key=lambda a:-a[0])
    for s,nm,T,q0,k,b in r[:12]: print(nm,T,'q0 %.3f'%q0,'jumper',k); show(s,b)
