from lib2 import *
e=start('a2','b78'); e.watch=True
for r in (20,40,60):
    lo(e,'b78'); KEY.clear(); e.go('R',r); e.go('',2); e.go('C_Up',2); a=[]
    while len(e.sp)<2 and len(e.log)<600: e.go(); a.append(e.st())
    print('r',r,e.sp,'len',len(e.log),'speed',round(a[-1]['z']-a[-2]['z'],2),round(a[-2]['z']-a[-3]['z'],2),'frozen',next(i for i in range(1,len(a)) if a[i]['z']!=a[i-1]['z']),flush=True)
e.close()
