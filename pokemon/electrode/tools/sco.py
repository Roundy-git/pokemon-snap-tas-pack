from base0 import *; import glob
for t in sys.argv[1:]:
    O=pickle.load(open('/tmp/w/%s.so'%t,'rb')); I=[i for i,o in enumerate(O) if o['ph']]; R=dict(zip(I,prun([O[i]['ph'] for i in I]))) if I else {}
    for i,o in enumerate(O):
        r=o['r']; x=R.get(i); 
        if not x: print(t,'nophoto',{k:v for k,v in r.items()},'thr',o['thr'],'hit',o['hit'],o['log'][-1:]); continue
        p=o['ph']; k=[(getpk(p,j)[0],struct.unpack('>I',p[0x20+24*j:0x24+24*j])[0]>>19) for j in range(4)]; E=struct.unpack('>6f',p[8:32]); 
        print(t,x['score'],x['same'],'X',r['X'],'T',r['T'],'A',r['A'],'thr',o['thr'],'hit',o['hit'],'t',[(round(a,1),b) for a,b in k if b<200],'eye',[round(v,1) for v in E[:3]],'yaw',round(math.atan2(E[3]-E[0],E[5]-E[2]),4) if 0 else '',x['clr'][:3],x['tot'][:3],o['log'][-8:-7])
