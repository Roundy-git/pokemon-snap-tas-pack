from snipe import *
j=int(sys.argv[1]); b=SB('rn%d'%j,'tdx.State',secs=112); L=pickle.load(open('tdx.pk','rb')); t0=time.time(); b.load('tdx.State',L['log']); n=0
XS=list(range(5262,5800,11))[j::4]
def turn(a=False):
    global n
    b.press('C_Right' if n%2 else 'C_Left',2)
    if a: b.wait(2); b.press('A',2); b.wait(11)
    else: b.wait(15)
    n+=1; return b.st()
for X in XS:
    if time.time()-t0>98: break
    b.load('tdx.State',L['log']); n=0; s=b.st(); done=False
    while s['T']<X-9: s=turn()
    s=turn(True); Tx=s['T']
    while s['T']<6054: s=turn()
    p=b.slow(s,(5836.,-4477.)); q=b.slow(s,(5498.,-2010.)); print(X,Tx,'S1',hex(p['k'])[-5:],round(p['t']-(s['T']-6054)*.25,1),round(p['x']),round(p['z']),'S2',hex(q['k'])[-5:],round(q['t']-(s['T']-6054)*.35,1),round(q['z'],1),flush=True)
b.e.close()
