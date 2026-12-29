from z5 import *
AL.gout.restype=fl; D_=[]; rg=random.Random(4)
B=[ld(f) for f in sorted(glob.glob('pool4/*.p'),reverse=True)[:40:4]]
o=pickle.load(open(glob.glob('best/06170*')[0],'rb')); w=wb(open('st/w_c00.wb','rb').read()); w.nrand=0; B.append(steps(w,o[1],o[2],o[3])[1])
for q in range(120):
    z=cpw(rg.choice(B)); 
    if q>10:
        for v in z.v: v.x+=rg.gauss(0,14); v.z+=rg.gauss(0,14); v.yaw+=rg.gauss(0,.6); v.at=max(60.4,min(65,v.at+.2*round(rg.gauss(0,3))))
    if any(v.st!=EAT for v in z.v): continue
    AL.geo0.restype=fl; g0=6300-AL.geo0(C.byref(z),(fl*3)()); g=AL.gout(C.byref(z)); y0,p0=C.c_float.in_dll(AL,'AIMY').value,C.c_float.in_dll(AL,'AIMP').value
    if g<0: continue
    b=val(z,y0,p0,True); D_.append((b[0],g,g0,b[1]-y0,b[2]-p0))
A=np.array(D_); print(len(A)); h=A[A[:,0]>5000]; print(len(h),'new err mean',(h[:,1]-h[:,0]).mean(),'sd',(h[:,1]-h[:,0]).std(),'old',(h[:,2]-h[:,0]).mean(),(h[:,2]-h[:,0]).std(),'aim',h[:,3:].mean(0),h[:,3:].std(0)); print(np.round(h[np.argsort(-h[:,0])][:14]))
