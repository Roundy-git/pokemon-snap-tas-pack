from smooth import *
import pickle
H,M=pickle.load(open('/tmp/w/bz/s2h.p','rb')); C={}
for i,(s,c,t,(k,a,b)) in enumerate(H): m=dict(M[k]); m['A']+=a; m['B']-=b; m['zn']=48; C[f'q{i}']=m
part=int(sys.argv[1]); ks=list(C)[part::3]
ph,lg=run('/srv/bz/w/s1275.State',S0,{k:srun(**C[k]) for k in ks},f's3_{part}',t=60)
sys.path.insert(0,'/tmp/w/emu'); os.chdir('/tmp/w/emu'); from oracle import prun
r=prun(list(ph.values()),n=1)
for k,a in zip(ph,r): j=a['tot'].index(max(a['tot'])); print(k,H[int(k[1:])][:3],'real',a['score'],a['clr'][j],a['tot'][j],info(ph[k]),C[k])
pickle.dump((C,ph),open(f'/tmp/w/bz/s3_{part}.p','wb'))
