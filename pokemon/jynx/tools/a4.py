from a3 import *
tag=sys.argv[1]; kAs=[int(v) for v in sys.argv[2].split(',')]; Ks=sys.argv[3:]
e=Biz(tag,secs=113); t0=time.time(); xs=bell(-197,150); ys=bell(-2729,150)
for a in Ks:
    c,K,Ta,d=map(int,a.split(':')); s='/srv/bz/w/z%s.State'%a.replace(':','_')
    if not os.path.exists(s): pre=base(e,Ta,d,c,K,s); pickle.dump(pre,open(s+'.p','wb'))
    for kA in kAs:
        p=shoot(e,s,xs,ys,kA)
        if p is None: print('none',a,kA); continue
        E,y,pi,k=info(p); print(a,kA,[round(v,2) for v in E],round(y,4),round(pi,4),k,round(time.time()-t0),flush=True); open('/srv/bz/j/L_%s_%d.ph'%(a.replace(':','_'),kA),'wb').write(p)
e.close()
