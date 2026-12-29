# fin.py world seed secs per : from several gathered groups, search the last throws
from sr import *; import glob
wf,seed,secs,per=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]); w=ldw(wf); w.nrand=0; rg=random.Random(seed); G_=[]
for f in glob.glob('gat2_%s_*.p'%wf[2:-2]): G_+=list(pickle.load(open(f,'rb')).values())
G_.sort(key=lambda v:v[0]-w.step+100*v[4]-.5*v[5]); G_=G_[:60]; O=[]; t0=time.time(); k=0
def go(h):
    z=cpw(w)
    for a in h: AL.doact(co.c,C.byref(z),C.byref(Act(*a)))
    return z
while time.time()-t0<secs-per:
    v=rg.choice(G_); z=go(v[1]); k+=1; r=anneal(z,rg.choice([2,3,4,5]),None,per,seed*1000+k,300); B=judge(z,r)
    if B[0]: O.append((B[0],v[1]+r[1],B[1],r[0],v[2:])); 
    if B[0]>5450: print(seed,'guess',round(r[0]),'REAL',B[0],'n',len(v[1]),len(r[1]),'bt',B[1],sd(B[2][3]),v[2:],'|',B[3][B[3].index('main'):],flush=True)
O.sort(key=lambda r:-r[0]); print(seed,k,[(o[0],round(o[3])) for o in O[:8]]); pickle.dump(O,open('fin_%s_%d.p'%(wf[2:-2],seed),'wb'))
