import sys; sys.path[:0]=['/tmp/r']; from rl import *
# from block 4 start: go to egg, save state, throw apple at it, ride on with view held N/L/R/B
m=sys.argv[1]; e=Biz('rd'+m,secs=300); e.step(); e.load('/srv/bz/w/b4.State'); L=[]; t0=time.time(); n=0; hit=None; T=None
C={'N':'','L':'C_Left','R':'C_Right','B':'C_Left'}[m]
while time.time()-t0<100:
    c=cart(e) if e.w(0x80366BAC) else None
    b=''
    if n<900:
        if c and c['p']>.395 and hit is None: hit=n; m=='N' and e.save('/srv/bz/w/egg.State')
        if hit is not None and (n-hit)%50==20 and c['p']<.4: b='A'
    if c and c['p']>.41 and C:
        if T is None: T=n
        if n==T+5 or (m=='B' and n==T+40): b=C
    e.step(b); n+=1; c=cart(e)
    L.append((c,[q for q in pokes(e,(4,146,600,5))] if n%4==0 else None))
    if c['blk']>=5 and c['p']>.5: break
pickle.dump(L,open('/tmp/r/rd%s.p'%m,'wb')); print(m,n,hit,T,L[-1][0]); e.close()
