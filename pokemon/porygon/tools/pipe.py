exec(open('/tmp/w/drv.py').read()+open('/tmp/w/drv2.py').read()+open('/tmp/w/shots.py').read(),globals())
import json,io
def brief(): return tk(),P()[0],P()[1],[(b,a,p[0],p[2]) for b,a,p,_,_ in pk()]
def pipe(nm,src='s1',x3=(2508,2692),p2a=(2770,3195),p2b=(2460,3000),F1=(2383,2672),A2=(2400,2925),F2=(2372,2658),tF1=3650,tA2=3925,run=True):
    t='z'+tag+'_'+nm
    if src=='p1':
        ld('p1'); ap(2165,2290,tol=14,at=3068); ap(x3[0],x3[1],rs=x3,rtol=14,at=3126); ap(p2a[0],p2a[1],rs=p2a,rtol=30); hold(60); hold(60); print(nm,'r3',brief())
        ball(1,at=3440); ap(p2b[0],p2b[1],rs=p2b,rtol=22,at=3500); sv(t+'s1'); print(nm,'s1',brief())
    elif src: ld(src)
    right(-1.4,3580); LT.T=None; thr(F1[0],F1[1],F1,12,tF1); hold(60); sv(t+'j3'); print(nm,'j3',brief())
    pipe2(nm,t+'j3',A2,F2,tA2)
def pipe2(nm,src,A2,F2,tA2=3925):
    t='z'+tag+'_'+nm; ld(src); hold(100); 
    ap(A2[0],A2[1],rs=A2,rtol=20,at=tA2); a2=tk(); hold(1); ap(F2[0],F2[1],rs=F2,rtol=12); sv(t+'j5'); print(nm,'j5',brief())
    r=None
    for i in range(300):
        stp('C_Left' if i%2 else 'C_Right'); q=pk()
        if q[0][1]=='799e0' and q[0][4]>=80.5: break
    print('RES',json.dumps(dict(nm=nm,T0=tk(),a2=a2,m=P()[0],q=pk(),st=t+'j5')))
