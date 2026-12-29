from ctl import *
k=int(sys.argv[1]); e=Biz('n%d'%k)
for _ in range(10): e.step()
f='/srv/bz/w/c1s.State'
if k==0:
    e.load('/srv/bz/w/v5M.State'); i=0
    while e.w(0x80040CF4)<3030:
        e.step('B' if 18<=i<21 or 175<=i<178 else ''); i+=1
    e.save(f+'.t'); os.rename(f+'.t',f); print(k,'state',i,hex(lite(e)['s']))
while not os.path.exists(f): time.sleep(.3)
t0=time.time()
for th in [3128,3132,3136,3140,3144,3130,3134,3138,3142][k::3]:
  for extra in (None,):
    e.load(f); e.step(); L=drive(e,[(3046,'A'),(th,'A')],3224,logfull=(3150,3176))
    dr=[(S['T'],[d for d in S['dr'] if abs(d[2][0]+5568.9)>1],round(S['p'],4)) for S in L if 'dr' in S and any(abs(d[2][0]+5568.9)>1 for d in S['dr'])][:1]
    ch=[(b['T'],) for a,b in zip(L,L[1:]) if a['s']!=b['s']][:6]
    print(k,th,'calls',ch,'dr',dr,'em',emerg(L),flush=True)
    if time.time()-t0>70: break
e.close()
