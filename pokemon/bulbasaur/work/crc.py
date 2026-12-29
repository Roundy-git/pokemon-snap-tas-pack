from rate import *; import glob
C.crowd.argtypes=[dp,ct.c_int,d_,d_,ct.c_int,ct.c_int]
def crowd(s,ax,az,n,life=9999): s=np.array(s,'f8').ravel().copy(); C.crowd(s.ctypes.data_as(dp),len(s)//5,ax,az,n,life); return s.reshape(-1,5)
ST={4:1,9:2,5:3}
def fr(f): return [(m['x'],m['z'],m['yaw'],ST.get(AI.get(m['anim']),0),m['at']) for m in f['m']]
if __name__=='__main__':
    for nm in ['log_J1.p','log_J3.p','log_J4.p']+sys.argv[1:]:
        L=pickle.load(open(nm,'rb'))
        if 'L' in (L[0] if isinstance(L,list) else {}): L=L[0]['L']
        i=next(i for i,f in enumerate(L) if sum(s[3]==1 for s in fr(f))>=2 and any(it['st']==2 for it in f['it'])); f0=L[i]; ap=[it for it in f0['it'] if it['st']==2][-1]['p']
        print(nm,f0['T'],[round(a) for a in ap])
        for k in (30,80,120):
            if i+k>=len(L): break
            f=L[i+k]; s=crowd(fr(f0),ap[0],ap[2],f['T']-f0['T']); print('  T',f['T'],' sim',[[round(v,1) for v in r] for r in s]); print('        real',[[round(v,1) for v in r] for r in fr(f)])
