import subprocess,re,sys,pickle,time
pre,T0,rounds=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); S=eval(sys.argv[4]) # [(state,remaining)]
tg=sys.argv[5] if len(sys.argv)>5 else '(1200,1030)'
for k in range(rounds):
    J=[]
    for i in range(4):
        st,T=S[i%len(S)]; tag='%s%d%d'%(pre,k,i); J.append((tag,T,subprocess.Popen(['timeout','110','python3','h.py',tag,st,str(k*10+i),tg,str(T),'30','6'],cwd='/srv/bz',stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)))
    R=[]
    for tag,T,p in J:
        o=p.communicate()[0]; l=[x for x in o.split('\n') if x.startswith(tag)]
        if not l: print(tag,'FAIL',o[-150:].replace('\n',' '),flush=True); continue
        print(l[0],flush=True); m=re.search(r'end (\d+)',l[0]); n=re.search(r'NEXT (\d+)@',l[0]); g=re.search(r' m ([\d.]+)',l[0]); R.append((float(n[1]),'H'+tag,T-int(m[1]),float(g[1])))
    R=sorted(x for x in R if x[2]>250 and x[3]<.47)
    if not R: break
    S=[(x[1],x[2]) for x in (R[:2] if len(R)>1 and R[1][0]<R[0][0]+80 else R[:1])]; print('--',k,S,R[0][0],R[0][3],flush=True)
    if R[0][0]<15: break
