# hr.py world seed secs nmin nmax : hv.py, with the exact picture score in the later rounds
from rl2 import *
wf,seed,secs,a,b=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]); w=ldw(wf); w.nrand=0; rg=random.Random(seed); t0=time.time(); k=seed*100000; un=secs/100
def go(L,n,per,T,first=0):
    global k
    out=[]
    for r in L: k+=1; q=anneal(w,rg.randint(a,b),None if r is None else r[1],per*un,k,T); out.append(q if r is None or first or q[0]>r[0] else r)
    out.sort(key=lambda r:-r[0]); return out[:n]
L=go([None]*20,8,1.5,250); s1=L[0][0]; on(); L=go(L,3,4,110,1); s2=L[0][0]; L=go(L,3,10,60); on(False); O=[]
for r in L:
    B=judge(w,r,(0,))
    if B[0]: O.append((B[0],r[1],B[1],r[0]))
O.sort(key=lambda r:-r[0]); z=replay(w,O[0][1],O[0][2]); print(seed,round(s1),round(s2),[(o[0],round(o[3])) for o in O],'n',len(O[0][1]),desc(z),sd(shot(z)[3]),'t',round(time.time()-t0),flush=True)
pickle.dump(O,open('hr_%s_%d.p'%(wf[2:-2],seed),'wb'))
