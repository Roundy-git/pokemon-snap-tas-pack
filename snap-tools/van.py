import pickle,sys,glob; sys.path.insert(0,'/tmp/w')
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()): from f import bonus
R=[]
for f in glob.glob('/tmp/w/vis3_*.p'): m,r=pickle.load(open(f,'rb')); R+=[(bonus(*b) if b[1] else 0,b)+tuple(a) for a,b in zip(m,r)]
print(len(R),'P>=90 %.4f >=100 %.4f >=110 %.4f'%tuple(sum(q[0]>=k for q in R)/len(R) for k in(90,100,110)))
def tab(n,f):
    D={}
    for q in R: D.setdefault(f(q),[]).append(q[0])
    print(n,*[f"{k}:n{len(v)} m{sum(v)/len(v):.0f} {sum(b>=90 for b in v)}/{sum(b>=100 for b in v)}" for k,v in sorted(D.items())],sep=' | ')
tab('x',lambda q:round(q[2]/4)*4); tab('phase',lambda q:int(q[3])); tab('fx',lambda q:int(q[4]%1*5)); tab('fy',lambda q:int(q[5]%1*5)); tab('py',lambda q:int(q[5]//8)); tab('px',lambda q:int(q[4]//8)); tab('clr',lambda q:q[1][0]); tab('tot',lambda q:q[1][1])
