from snipe import *
b=SB('sp4','rb_s2.State',secs=110); p1=(5836.,-4477.); k=None; n=0
while True:
    b.press('C_Right' if n%2 else 'C_Left',2); b.wait(15); n+=1; s=b.st()
    p=b.slow(s,p1)
    if p and p['z']<-3500 and p['k']!=k: k=p['k']; print(s['T'],round(s['m'],3),hex(k)[-5:],round(p['t'],2),flush=True)
    if s['T']>6300: break
b.e.close()
