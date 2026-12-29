from p2 import *
def settle(r):
    # wait until the view stops turning
    p=ang(r.e)[0]; k=0
    while k<3:
        r.st(); h=ang(r.e)[0]; k=k+1 if abs(wrap(h-p))<.02 else 0; p=h
def shotrun(e,st,P,v,save=True):
    ap=P.get('ap',4146); r=R(e,st); sp=Sp(r,ks=('C_Left','C_Right')) if P.get('k') else Sp(r); sp.n+=P.get('n0',0); sp.gap=P.get('g0',17); r.st(); print(v,'head',math.degrees(ang(e)[0]),'S',math.degrees(bear(r,P['S'])),flush=True)
    while not sp.step(bear(r,P['S'])+math.radians(P.get('o1',0)),ap+P['ts']):
        if r.t()>ap+P['ts']+60: print(v,'no throw',[(l[0],round(math.degrees(l[2][0]))) for l in r.L[::8] if l[2]]); sys.exit()
    s=r.last; ms=cart(e)[1]
    settle(r); tn(r); settle(r); b=r.fire(WB,tmin=s+P.get('d',46),tmax=s+P.get('d',46)+P.get('dx',16),tol=.012); H=b+24; TP=H+P.get('ph',165); mb=cart(e)[1]
    settle(r); r.c('C_Left'); settle(r); P.get('late') and (spin(r,b+P['da']-P.get('la',34),ks=('C_Right','C_Left'),gap=P.get('sg',17)),settle(r)); a=r.fire(WA,tmin=b+P.get('da',46),tmax=b+P.get('da',46)+P.get('ax',14),tol=.012); ma=cart(e)[1]
    print(v,P,'s,b,a',s,b,a,r.th[1:],'m',[round(x,3) for x in (ms,mb,ma)],'cp',round(cart(e)[2],2),flush=True); return r,s,b,a,TP
if __name__=='__main__':
    v=sys.argv[1]; st=sys.argv[2]; P=eval('dict(%s)'%sys.argv[3]); e=Biz('p3'+v,secs=68); r,s,b,a,TP=shotrun(e,st,P,v)
    n=0
    if not P.get('late'): n=spin(r,TP-P.get('tz',52),ks=('C_Right','C_Left')); settle(r)
    r.st(); e.save('/srv/bz/w/Q%s.State'%v); pickle.dump((P,r.L,list(e.log),s,b,a,TP),open('/srv/bz/j/Q%s.p'%v,'wb')); print(v,'zoom from',r.t(),n,[round(x,3) for x in cart(e)[1:]],round(math.degrees(ang(e)[0])),flush=True)
    am=Aim(sl=10,lim=70); k=0; C=[]; sh=0
    while r.t()<TP+P.get('ext',24):
        g,q=P2(e); A=[x for x in geos(e) if hex(x['o'])[-5:]=='f1398'][0]; aa=ang(e); C.append((r.t(),g['p'],g['yaw'],g['t'],A['p'],A['yaw'],A['t'],q['p'],cart(e),aa)); k+=1; x=y=0
        if k>10: x,y=am.go(wrap(P.get('YAW',2.75)-aa[0]),P.get('PIT',-.05)-aa[1],True)
        r.st('Z',x,y)
        if not sh and r.t()>=TP: e.shot('/srv/bz/w/p3%s.png'%v); sh=1
    pickle.dump(C,open('/srv/bz/j/p3%s.p'%v,'wb')); pickle.dump(list(e.log),open('/srv/bz/j/p3%s.log'%v,'wb'))
    for c in C[-24::8]: print(' ',v,c[0],'B',[round(x) for x in c[1]],round(c[2],2),'A',[round(x) for x in c[4]],round(c[5],2),round(c[6],1),'S',[round(x) for x in c[7]],'m %.3f cp %.2f'%c[8][1:],'E',[round(x) for x in c[9][2]],round(c[9][0],3),round(c[9][1],3))
    e.close()
