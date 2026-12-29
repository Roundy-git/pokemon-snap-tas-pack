from lib2 import *
from zb import PA
e=start('b8','pre'); e.watch=True
def age(nm,z,b):
    i={'HL':0,'HR':1,'LOW':2}[nm]; o=(-1000,0,-6000) if b==3 else (0,0,0); p=np.array([z['x']+o[0],z['y'],z['z']+o[2]]); d=np.linalg.norm(PA[i][:,:3]-p,axis=1); k=int(d.argmin()); return round(k+0.0,1),round(float(d[k]),1)
import numpy as np
C=[('hr_%d'%n,'hr_%d'%n,'LLR') for n in (20,24,28,32)]+[('bk%d'%w,None,w) for w in (0,2,4,6)]
OUT={}
def turn(b,n=16): e.go(b,2); e.go('',n)
for nm,S,a in C:
    if S:
        lo(e,S); e.go(); e.sp={'HL':0,'HR':0}; base=pickle.load(open(S+'.log','rb'))
        for c in a: turn('C_Left' if c=='L' else 'C_Right')
    else:
        base=pickle.load(open('pre.log','rb')); lo(e,'pre'); KEY.clear(); e.go(); e.go('',a); turn('C_Left'); turn('C_Left')
        while 'HR' not in e.sp and len(e.log)<200: e.go()
        for c in 'LLR': turn('C_Left' if c=='L' else 'C_Right')
    while 'LOW' not in e.sp and len(e.log)<300: e.go()
    e.save('/srv/bz/w/L_%s.State'%nm); pickle.dump(base+e.log[1:],open('L_%s.log'%nm,'wb')); s0=e.st(); D0=e.w(0x80040CF8); n0=len(e.log)
    turn('C_Left' ,16); turn('C_Right',16); turn('C_Left',16); s=e.st(); Z=e.zub(); A={k:age(k,z,s['b']) for k,z in Z.items()}; at={k:z['at'] for k,z in Z.items()}; bob=cam(e)[1]-s['y']
    a={k:v[0] for k,v in A.items()}; print(nm,'LOW T',e.sp['LOW'][0],'z',round(s0['z'],1),'| T',s['T'],'ages',A,'gaps',a['HL']-a['HR'],a['HR']-a['LOW'],'T-aLOW',s['T']-a['LOW'],'at',at,'bob',round(bob,1),'pred',round(99.93+39.87*math.sin(math.radians(1.498*s['T']))+3.4*math.cos(math.radians(1.498*s['T'])),1),'z',round(s['z'],1),flush=True); OUT[nm]=(s,a,at,bob)
pickle.dump(OUT,open('cand.p','wb')); e.close()
