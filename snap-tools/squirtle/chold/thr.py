import pickle,glob,math,re
import numpy as np
gz=lambda z:z+(4000 if z<2500 else 0)
OUT=[]
for f in glob.glob('/tmp/w/[UQPJFG][0-9]*_*.sq'):
    try: L=pickle.load(open(f,'rb'))
    except Exception: continue
    K={r[0]:r for r in L}; M=max(K)
    for x in open(f[:-2]+'txt'):
        if 'apple' not in x: continue
        k,ax,az,c=[int(v) for v in re.findall(r'-?\d+',x)]
        if k not in K: continue
        prev=[(i[0],gz(i[2])) for i in K[k][3]]; cur=None; still=0; res=None
        for t in range(k+1,min(k+130,M)):
            if t not in K: break
            I=[(i[0],i[1],gz(i[2])) for i in K[t][3]]
            if cur is None:
                e=K[t][1]; n=[i for i in I if math.dist((i[0],i[2]),(e[0],e[2]))<170 and all(math.dist((i[0],i[2]),p)>25 for p in prev)]
                if n: cur=n[0]; vel=(0,0)
                elif t>k+14: break
                continue
            q=min(I,key=lambda i:math.dist((i[0],i[2]),(cur[0]+vel[0],cur[2]+vel[1])),default=None)
            if q is None or math.dist((q[0],q[2]),(cur[0]+vel[0],cur[2]+vel[1]))>60: res=('gone',cur[0],cur[2],t-k,still); break
            vel=(q[0]-cur[0],q[2]-cur[2]); still=still+1 if vel==(0,0) else 0; cur=q
            if still>=10: res=('rest',cur[0],cur[2],t-k-10,cur[1]); break
        e=K[k][1]; e0=K[max(k-3,min(K))][1]
        if res: OUT.append((round(e[0]),round(e[2]),(e[0]-e0[0])/3,ax,az)+res)
pickle.dump(OUT,open('/tmp/w/thr.p','wb')); print(len(OUT)); r=[o for o in OUT if o[5]=='rest']; print('rest',len(r),'gone',len(OUT)-len(r)); print('time to rest',np.percentile([o[8] for o in r],[5,25,50,75,95]))
z=[o for o in r]; print('off',np.percentile([math.dist(o[3:5],o[6:8]) for o in z],[10,25,50,75,90]))
for o in r[:12]: print(o)
