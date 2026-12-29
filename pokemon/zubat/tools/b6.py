from lib2 import *
e=start('b6','hr_28'); e.go(); z=e.st()['z']; print('z0',z); O=[]
for b,g in (('C_Left',18),('C_Left',18),('',20)):
    for i in range(g):
        e.go(b if i<2 else ''); s=e.st(); O.append('%s%d:%.1f'%('*' if b and i==0 else '',s['T'],s['z']-z)); z=s['z']
print(' '.join(O)); e.close()
