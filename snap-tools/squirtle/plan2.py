from sqm import *; import pickle
L=pickle.load(open('/tmp/w/sq0.p','rb')); L=[S for S in L if S['f']>=700 and S['p']]
def glob(P,z): return P
prev=None; off=0; T={}; C=[]
for S in L:
    e=S['eye'][:]; 
    if prev and e[2]+off<prev-1000: off+=4000
    prev=e[2]+off; C.append((S['f'],e[0],e[1],prev,off))
    for q in S['p']:
        if q['flags']==0: T.setdefault(hex(q['obj'])[-4:],{})[S['f']]=(q['P'][0],q['P'][1],q['P'][2]+off)
names=dict(zip(T,'ABCDE')); 
for o,t in T.items():
    print(o,'visible',min(t),max(t)); out=[]
    for f,x,y,z,of in C:
        if f%20: continue
        r=None
        for tf in range(4,110,2):
            if f+tf in t:
                p=t[f+tf]; d=math.hypot(p[0]-x,p[2]-z)
                if d<tf*46/2: r=(tf,d,p); break
        if not r or f not in t: continue
        tf,d,p=r; yaw=math.atan2(p[0]-x,p[2]-z); l=launch(*p,yaw)
        of2=(l[0],l[2]); side='LEFT' if l[3] not in BAD and l[2]<4400 and l[0]>-1000 else 'FAR' if l[3] not in BAD else 'water'; out.append((f,d,l,side)) if side!='water' else None; 0 and out.append(f"{f}:d{d:.0f} -> ({l[0]:.0f},{l[2]:.0f}) {'WATER' if l[3] in BAD else 'ROCK' if l[3]=='7f6633' else 'bank'}")
    print('\n'.join(f'{a} d{b:.0f} ({c[0]:.0f},{c[2]:.0f}) {c[3]} {k}' for a,b,c,k in out))
