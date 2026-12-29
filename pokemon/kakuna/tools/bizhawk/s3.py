from shoot import *; import shoot
def approach(e,ro,cd,S):
    e.load('/srv/bz/w/n900_1998.State'); n0=e.n; sk=Stick(2.5,60)
    for i in range(700):
        s=st(e); m=s['k']+s['p']; ls=s['ls']
        if ls>=2264: break
        b='R' if 1817<=ls<1930 else ''
        if m<1.32: wx=0
        elif s['c']<cd and m<1.47: wx=-h(wrap(tang(m)-ro-s['yaw']),70,.02)
        else: wx=-h(wrap(tang(m)-s['yaw']),70,.02)
        x,y=sk.go(wx,0); x=0 if abs(x)<7 else x; e.step(b,x,0)
    e.save(S); return e.log[n0:],s
if __name__=='__main__':
    tag=sys.argv[1]; e=Biz(tag,secs=200); e.step(); O=[]
    for ro,cd in json.loads(sys.argv[2]):
        shoot.S0='/srv/bz/w/k_%s_%g_%g.State'%(tag,ro,cd); lg0,s=approach(e,ro,cd,shoot.S0)
        for T,y,p in ((178,1.706,.37),):
            L,new,lg=shoot.shoot(e,y,p,T); q=new[-1]; O.append(('%g/%g/%d'%(ro,cd,T),L,new,lg0+lg,shoot.S0)); print(O[-1][0],[round(v,2) for v in struct.unpack('>3f',q[8:20])],[round(z[1][1]) for z in L[-19]['P'] if z[0]==14],round(L[-19]['c'],3),flush=True)
    pickle.dump(O,open(tag+'.p','wb')); e.close()
