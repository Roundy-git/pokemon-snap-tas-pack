from B import *
import pickle,time,random
import numpy as np
w=int(sys.argv[1]); random.seed(w+50); e=Biz('t44_%d'%w,secs=85); e.step(); t0=time.time(); R=[]
a,m,gap,ln=17,14,13,73; on=set(range(a,a+m))|set(range(a+m+gap,a+ln+gap)); N0=[110,125,140,150][w]
e.load('/srv/bz/w/T15.State')
def inp(n): return ('R' if n in on else ''),(-100 if 50<=n<78 else 0),(100 if 50<=n<80 else 0)
for n in range(N0): e.step(*inp(n))
e.save('/srv/bz/w/H%d.State'%w)
def st(): return {k[1]:v for k,v in stars(e).items() if k[0]==121}
def view():
    c=cart(e); d=np.array(c['at'])-c['eye']; return float(np.arctan2(d[0],d[2])),float(np.arctan2(d[1],np.hypot(d[0],d[2]))),c['eye']
s=st(); v=view(); print(w,'view',[round(x,2) for x in v[:2]],'eye',[round(x) for x in v[2]],{k:(round(float(np.arctan2(q['p'][0]-v[2][0],q['p'][2]-v[2][2])),2),round(float(np.arctan2(q['p'][1]-v[2][1],np.hypot(q['p'][0]-v[2][0],q['p'][2]-v[2][2]))),2),round(float(np.linalg.norm(np.array(q['p'])-v[2])))) for k,q in s.items()},flush=True)
wr=lambda a:(a+np.pi)%(2*np.pi)-np.pi
# reference yaw per step count
def run(sx,sy,nf,B,L=60):
    e.load('/srv/bz/w/H%d.State'%w); o=[]
    for i in range(L):
        b,_,_=inp(N0+i); 
        if B and i==nf: b=(b+' B').strip()
        e.step(b,sx if i<nf else 0,sy if i<nf else 0); q=st(); o.append((cart(e)['T'],{k:(z['yaw'],z['p']) for k,z in q.items()}))
    return o
ref=run(0,0,0,0,66); rt={k:float(np.median([wr(ref[i+1][1][k][0]-ref[i][1][k][0]) for i in range(60)])) for k in(2,3)}
while time.time()-t0<62:
    sx,sy,nf=random.randint(-110,110),random.randint(-110,110),random.choice([1,3,6,10,15]); o=run(sx,sy,nf,1); hit={}
    for k in(2,3):
        d=[wr(o[i+1][1][k][0]-o[i][1][k][0]) for i in range(len(o)-1)]; f=[i for i,x in enumerate(d) if x>rt[k]+.06]
        if f: hit[k]=(f[0],len(f),round(float(np.degrees(np.median([d[i] for i in f])-rt[k])),2))
    R.append((sx,sy,nf,hit))
print(w,len(R),'spin deg/step',{k:round(np.degrees(v),2) for k,v in rt.items()},'hits',[r for r in R if r[3]][:8],sum(bool(r[3]) for r in R)); pickle.dump(R,open('t44_%d.p'%w,'wb')); e.close()
