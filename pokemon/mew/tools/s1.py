import sys; sys.path.insert(0,'/root/w/t'); from lib import *
import time
A=int(sys.argv[1]); e=B('s%d'%A,secs=280); e.step(); t=time.time(); n=0; odd=[]
bp=lambda: e.w(e.w(0x8034AB98)+0x58)
for s in range(1,13):
  for dz in ([None,-2,-1] if A else [0,1,2]):
    e.load(O+'pf3.st'); e.step('A'); z=99 if dz is None else s+dz
    for k in range(1,95):
        b=[]
        if k>=z: b.append('Z')
        if k in(s,s+1): b.append('Start')
        if k in(s+36,s+37): b.append('Start')
        e.step(' '.join(b)); 
    m=e.mew(); g=e.w(bp()+0xAC); n+=1
    if m['h2']!=0 or g not in(0x8034b418,0x8034b448): odd.append((s,dz,m['h2'],hex(g),m['an']))
print('hit+pause trials',n,'odd',odd,int(time.time()-t)); e.close()
