from L import *
# own ride from the menu: River (3 down), hold R, look left
mode=sys.argv[1]; e=Biz('g'+mode,secs=600); menu(e,3); t0=time.time(); R=[]; last=None; n0=e.n
while time.time()-t0<105:
    c=cart(e) if e.w(0x80366BAC) and e.w(0x80382C30)>>24==0x80 else None
    b='R' if e.n>170 else ''
    if e.n==172: b='A'
    if c and c['blk']>=0:
        R.append((e.n,c['T'],c['blk']+c['p'],c['lat'],[round(v) for v in c['eye']]))
        if mode=='L' and e.n==260: b='R C_Left'
        if len(R)>1 and int((c['blk']+c['p'])*10)!=int(R[-2][2]*10): print(R[-1],hex(e.w(0x80040F40)),flush=True)
        if c['blk']+c['p']>3.9: break
    e.step(b)
    if e.n%600==0: e.shot('/srv/st/g%s%d.png'%(mode,e.n))
e.save('/srv/st/g%s.State'%mode); pickle.dump((e.log,R),open('/tmp/cl/g%s.p'%mode,'wb')); e.close()
