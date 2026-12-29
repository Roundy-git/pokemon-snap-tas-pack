from nat import *
import pickle
H,M=pickle.load(open('/tmp/w/bz/n2h.p','rb'))
def split(v):
    if v==0: return []
    if abs(v)<7: s=1 if v>0 else -1; return [v+10*s,-10*s]
    n=-(-abs(v)//60); q=[int(abs(v)//n)]*n
    for i in range(abs(v)-sum(q)): q[i]+=1
    return [w if v>0 else -w for w in q]
T={};C={}
for i,(s,c,t,(k,a,b)) in enumerate(H):
    X=split(a);Y=split(-b); n=max(len(X),len(Y)); X+=[0]*(n-len(X)); Y+=[0]*(n-len(Y))
    m=dict(M[k]); m['corr']=list(m['corr'])+[(180+j,X[j],Y[j]) for j in range(n)]; C[f'h{i}']=m; T[f'h{i}']=nat(**m)
import threading; part=int(sys.argv[1]); ks=list(T)[part::3]
ph,lg=run('/srv/bz/w/s1275.State',S0,{k:T[k] for k in ks},f'n3_{part}',t=118)
sys.path.insert(0,'/tmp/w/emu'); os.chdir('/tmp/w/emu'); from oracle import prun
r=prun(list(ph.values()),n=1)
for k,a in zip(ph,r): j=a['tot'].index(max(a['tot'])); print(k,H[int(k[1:])][:3],'real',a['score'],a['clr'][j],a['tot'][j],info(ph[k]))
pickle.dump((C,ph),open(f'/tmp/w/bz/n3_{part}.p','wb'))
