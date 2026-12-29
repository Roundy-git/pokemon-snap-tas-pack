from lib2 import *
e=start('b5','hr_28'); e.watch=True
base=pickle.load(open('hr_28.log','rb'))
def run(q,n=None,S='hr_28'):
    lo(e,S); e.go(); e.sp={'HL':0,'HR':0}; z=[]
    for b,g in q:
        if b: e.go(b,2); e.go('',g-2)
        else: e.go('',g)
    while 'LOW' not in e.sp and len(e.log)<150: e.go()
    s=e.st()
    if n: e.save('/srv/bz/w/%s.State'%n); pickle.dump(base+e.log[1:],open(n+'.log','wb'))
    return e.sp['LOW'][0],s['T'],round(s['z'],1)
U=('C_Up',4); L_=('C_Left',18); R_=('C_Right',18)
for k in range(0,6): print('U%d LRL'%k,run([U]*k+[L_,R_,L_]),flush=True)
for k in range(0,5): print('L R U%d L'%k,run([L_,R_]+[U]*k+[L_]),flush=True)
print('LLU?',run([L_,L_,('C_Up',18)]),run([L_,L_,('C_Up',18),U]),run([L_,L_,('C_Up',18),U,U]))
e.close()
