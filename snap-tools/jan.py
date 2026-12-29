import pickle,glob
R=[]
for f in glob.glob('/tmp/w/joint_*.p'): m,r=pickle.load(open(f,'rb')); R+=[a+b for a,b in zip(r,m)]
def line(v): return f"n{len(v)} med{sorted(q[0] for q in v)[len(v)//2]} bon{sum(q[1] for q in v)/len(v):.0f} "+'/'.join('%.1f'%(100*sum(q[0]>=k for q in v)/len(v)) for k in(4400,4450,4470,4490,4500))
print('cols: %>=4400/4450/4470/4490/4500'); print('all',line(R),'max',max(q[0] for q in R))
for n,f in(('x',lambda q:round(q[4]/4)*4),('phase',lambda q:int(q[5])),('spot',lambda q:q[6]),('yaw',lambda q:q[7]),('beat',lambda q:(q[7],q[8]))):
    D={}
    for q in R: D.setdefault(f(q),[]).append(q)
    for k,v in sorted(D.items()): print(n,k,line(v))
