from lib import *; import pg,time
tag=sys.argv[1]; e=Biz('tw'+tag); e.step(); e.load('/srv/bz/w/rivb_3.8.st')
fw(e,0x80366BA8,float(sys.argv[2])); sy=int(sys.argv[3]); ny=int(sys.argv[4]); sx=int(sys.argv[5]); thr=float(sys.argv[6])
P=None; w0=0
for i in range(400):
    x=y=0
    if 10<=i<10+ny: y=sy; x=sx
    idx,p,c=prog(e)
    b='R'
    if idx+p>=thr and not w0: b='R B'; w0=i; 
    e.step(b,x,y)
    if i%20==0 or i==w0:
        idx,wp,E,A=pos(e); v=[e.rf(0x80382CA0+4*k) for k in range(3)]; d=[a-b for a,b in zip(A,E)]; n=math.dist(A,E) if 0 else sum(q*q for q in d)**.5
        print(i,round(idx+prog(e)[1],3),round(prog(e)[2],2),[round(q) for q in E],'view',round(np.arctan2(d[0],d[2]),3),round(np.arcsin(d[1]/n),3),'n',round(n),'V',[round(q,2) for q in v],e.w(0x80040CF4),flush=True)
    if w0 and i>w0+30: break
for k in range(16):
    o=e.w(0x8004A9E8+4*k); r=[]
    while o>>24==0x80 and len(r)<12:
        do=e.w(o+0x48)
        try: r.append((hex(o),e.w(o)&0xffff,[round(q) for q in pg.pos(e,do)[0]]))
        except Exception: r.append(hex(o))
        o=e.w(o+4)
    if r: print(k,r)
e.shot('/tmp/w/tw%s.png'%tag); e.close()
