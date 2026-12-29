from s2bot import *
b=SB('sp3','rb_s2.State',secs=110); p1=(5836.,-4477.); k=None; R=[]
while True:
    b.step(); s=b.st()
    if s['T']>6330: break
    p=b.slow(s,p1)
    if p and p['z']<-3500:
        R.append((s['T'],p['k'],round(p['t'],2)))
        if p['k']!=k: k=p['k']; print(s['T'],round(s['m'],3),hex(k)[-5:],round(p['t'],2),flush=True)
print(R[-1]); print([r for r in R if r[0]%240 in(54,55,61,62)]); b.e.close()
