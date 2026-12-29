# fine aim search with the game's own scorer on the best recorded photos
import sys; TG=sys.argv[1].split(','); NN=int(sys.argv[2])
exec(open('/tmp/m/ra.py').read().split("def job(k)")[0].replace("A=sys.argv[:]","A=['x','%s']"%TG[0]))
import random
P={};B={}
for s in TG:
    p=pickle.load(open(s+'.ph','rb')); b=pickle.load(open(s+'.ra','rb')); 
    for k in b: P[(s,)+k]=p[k]; B[(s,)+k]=b[k]
seen=set(); ks=[]
for k in sorted(B,key=lambda k:-B[k][0]):
    if P[k] in seen: continue
    seen.add(P[k]); ks.append(k)
for k in ks[:NN]:
    y0,p0=B[k][5:7]; C=[(y0,p0)]+[(y0+random.uniform(-.07,.07),p0+random.uniform(-.03,.03)) for _ in range(260)]; R=ver.oracle.prun([re(P[k],*a) for a in C]); o=sorted(zip([r['score'] for r in R],C,[r['same'] for r in R]),reverse=True); b=o[0][0]; ok=[a for s,a,_ in o if s>=4310]
    print(k,'coarse',B[k][0],'fine',b,o[0][2],[round(float(v),4) for v in o[0][1]],'n>=4310:',len(ok),flush=True); pickle.dump(o,open('rb_%s_%s_%s.p'%(k[0],k[2],k[4]),'wb'))
