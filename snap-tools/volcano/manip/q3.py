import pickle,glob
Q={2:1,10:1,5:4,9:4,7:6}
v=1; U=[None]
for i in range(20000): v=(v*0x343FD+0x269EC3)&0xffffffff; U.append((v>>16)/65536)
S=set()
for f in glob.glob('/tmp/w/rt/[hj]*.p'):
    try: a,ev,log=pickle.load(open(f,'rb'))
    except: continue
    sp=[x for x in ev if x[1] in('growlithe','ARCANINE')]
    if not sp or a['throws'][0][1]!=1: continue
    s=sp[0][0]; L=dict(log); t=L[s]-L[s-1]
    if t in Q: i=L[s-1]; S.add((Q[t],i,tuple(round(U[i+k],3) for k in range(1,6))))
for x in sorted(S,key=lambda x:x[2]): print(x)
