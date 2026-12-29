from snipe import *
src=sys.argv[1]; E=int(sys.argv[2])
b=SB('ra'+src,src+'.State',secs=300); L=pickle.load(open(src+'.pk','rb')); b.load(src+'.State',L['log']); n=0; s=b.st(); print(s['T'],s['m'],s['yaw']); pk=0
while s['T']<E:
    b.press('C_Right' if n%2 else 'C_Left',2); b.wait(15); n+=1; s=b.st()
    p=b.slow(s,(5836.,-4477.)); q=b.slow(s,(5498.,-2010.))
    if (p['k'],q and q['k'])!=pk: pk=(p['k'],q and q['k']); print(s['T'],round(s['m'],4),hex(p['k'])[-5:],round(p['t'],1),round(p['x'],1),round(p['z'],1),round(p['yaw'],2),'S2',q and (hex(q['k'])[-5:],round(q['t'],1),round(q['x'],2),round(q['z'],2)),flush=True)
b.e.close()
