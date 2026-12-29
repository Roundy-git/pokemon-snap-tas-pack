from snipe import *
b=SB('rn9','tdx.State',secs=560); L=pickle.load(open('tdx.pk','rb')); b.load('tdx.State',L['log']); n=0; s=b.st()
while s['T']<8600:
    b.press('C_Right' if n%2 else 'C_Left',2); b.wait(15); n+=1; s=b.st()
    p=b.slow(s,(5836.,-4477.)); print(s['T'],hex(p['k'])[-5:],round(p['t'],1),end=' | ',flush=True)
b.e.close()
