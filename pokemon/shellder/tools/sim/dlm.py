# dlm.py n files : quick score (HT env) of many shoot results; each file gets n anneals; prints best per file
import sys as _s; _n=_s.argv[1]; _s.argv=[_s.argv[0]]+_s.argv[2:]
src=open("/tmp/sh/s/dl.py").read().split("if __name__=='__main__':\n    T=")[0]; exec(src)
if __name__=='__main__':
    n=int(_n); T=pickle.load(open('R_fp.p','rb'))[:3]+pickle.load(open('R_l2.p','rb'))[:3]; J=[]
    for j in range(len(rs)):
        for i in range(n): v=T[i%6][2].copy(); v[11]=v[18]=0; J.append(((0,7,0),i+11,float(os.environ.get('SE','2.5')),(j*len(D)+(180//n*i+7)%len(D),v),90.))
    with mp.Pool(4) as p: R=p.map(runp,J,1)
    G={}
    for r in R: G.setdefault(ID[r[3]][0],[]).append(r)
    for j in sorted(G,key=lambda j:-max(r[1] for r in G[j])):
        z=sorted(G[j],key=lambda a:-a[1])[:3]; print(j,rs[j].get('cfg',[''])[0],'k',rs[j]['k'],PA[j*len(D)][:4].astype(int).tolist(),'q %.4f'%rs[j]['q'][0],len(G[j]),[(round(r[1]),ID[r[3]][1],BAA[r[3]].round().astype(int).tolist(),r[2][12:15].astype(int).tolist()) for r in z])
