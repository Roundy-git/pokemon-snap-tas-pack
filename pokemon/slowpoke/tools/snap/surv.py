import sys,time; j=int(sys.argv[1]); mp=float(sys.argv[2]); t0=time.time(); sys.argv=['x']
import shot2; from shot2 import *
b=SB('sv%d'%j,'xc_s3.State',secs=112); V=[(n,a) for a in (2,7,11) for n in range(2,24,3)]
L0=None
for bn,ba in V[j::4]:
    if time.time()-t0>85: break
    shot2.BN,shot2.BA=bn,ba; os.environ['XT']='66'
    s=ride(b,'xc_s3',6150,6298,mp,.000375,log=lambda *a:None); m=s['m']; r=[]
    while s['T']<6298:
        b.wait(12); s=b.st(); p=b.slow(s,(6167.,-5909.)); q=b.slow(s,(5498.,-2003.)); r.append((s['T'],hex(p['k'])[-5:],round(p['t'],1)))
    print(bn,ba,'m@Tz',round(m,4),r[0],r[-1],'S2',hex(q['k'])[-5:],round(q['t'],1),round(time.time()-t0),flush=True)
b.e.close()
