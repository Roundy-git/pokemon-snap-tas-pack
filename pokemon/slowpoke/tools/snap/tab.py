from snaplib import *
TG=[(4595,-4462),(4979,-4760),(5369,-5069),(5717,-5422),(6058,-5781),(6200,-5930)]; w=int(sys.argv[1])
A=sorted([r for j in (1,2) for r in spots(1,j)[0] if r['lv']<=4 and .0<r['m']<.53],key=lambda r:r['m'])
for r in A[w::4]:
    a=[]
    for cp in (.25,.5,.75):
        E,Q,PV=snap(r,cp)
        if math.hypot(PV[0],PV[2])<6: a.append('-'); continue
        a.append(''.join(str(i+1) if aim(E,PV,(t[0]-130,t[1]+40)) else '.' for i,t in enumerate(TG)))
    print('%.4f line%d lv%d J%4d'%(1+r['m'],r['j'],r['lv'],math.hypot(r['J'][0],r['J'][2])),a,flush=True)
