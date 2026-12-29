from lib2 import *
def sig(e): s=e.st(); return s['T'],e.w(0x80040CF8),round(s['z'],2),[round(z['at']) for z in pokes(e)][:4],hex(e.w(0x80040F40))
m=sys.argv[1]; e=R('j0'+m,secs=900); e.watch=False; e.sp={}
if m=='ref':
    e.step(); 
    for s in ('start','b78d6','pq6_5_7','V6_5_28_6'): lo(e,s); print(s,sig(e)); e.step(); print('  +1',sig(e))
else:
    menu(e,4)
    while e.n<510: e.step()
    print('n',e.n,sig(e)); L=pickle.load(open('b78d6.log','rb')); print(len(L),L[0],L[388:391]); pre=int(m)
    e.save('/srv/bz/w/n510.State'); pickle.dump(e.log,open('menu.log','wb'))
    for x in L[1-pre:] if pre<=1 else L: e.step(*x)
    print('end',sig(e))
e.close()
