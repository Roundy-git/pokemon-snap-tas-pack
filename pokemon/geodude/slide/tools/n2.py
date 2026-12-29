from r4 import *
def tn(r):
    for _ in range(4):
        h=math.degrees(ang(r.e)[0]); 
        if 0<h<78: break
        r.c('C_Right' if h>=78 else 'C_Left'); r.wait(r.t()+13)
    r.am=None
def coll(e,o): u=e.w(o+0x58); return tuple(e.rf(u+4*(64+i)) for i in range(3))
def P2(e): q=[x for x in objs(e) if x['id'] in(74,28) and hex(x['o'])[-5:] in('f3158','08fc0')]; return [x for x in q if x['id']==74][0],[x for x in q if x['id']==28][0]
if __name__=='__main__':
    v=sys.argv[1]; st=sys.argv[2]; TR=eval(sys.argv[3]); e=Biz('n2'+v,secs=68); t0=time.time(); ap=4146
    for i,P in enumerate(TR):
        if time.time()-t0>40: break
        r=R(e,st); r.wait(ap+P.get('tl',178)); tn(r); s=r.fire(P['S'],tmin=ap+P['ts'],tmax=ap+P['ts']+12,tol=.012)
        b=r.fire(WB,tmin=s+P['d'],tmax=s+P['d']+14); C=[]; hit=None; cb=cart(e)
        while r.t()<b+190:
            g,q=P2(e); C.append((r.t(),g['p'],coll(e,g['o']),q['p'],coll(e,q['o']),q['t'],g['yaw'],g['t'],cart(e)[1:],ang(e)[2] if cam(e) else None))
            if hit is None and abs(g['p'][0]-5240.8)>1: hit=r.t()
            if r.t()>b+52 and hit is None: break
            r.st()
        pickle.dump((P,r.L,list(e.log),C,s,b,hit),open('/srv/bz/j/n2%s%d.p'%(v,i),'wb')); sq=[(l[0],p) for l in r.L for p in l[3] if p[0]==28]; rs=[t for (t0_,p0),(t,p) in zip(sq,sq[1:]) if p[4]<p0[4]-1 and p[4]<1.3 and t>s+4][:1]
        print(v,i,P,'s',s,r.th[0][2:5],'b',b,r.th[1][2:5],[round(x,3) for x in cb[1:]],'S react',rs,[round(c) for c in C[2][3]],end=' ')
        if hit is None: print('miss',flush=True); continue
        m=[(c[0],c[1]) for c in C if c[0]>hit+16]; sl=sum(1 for a,b2 in zip(m,m[1:]) if math.dist(a[1],b2[1])>1); print('hit',hit,'moving',sl,'end',[round(c) for c in C[int(len(C)*.8)][1]],[round(c) for c in m[-1][1]],round(C[-1][6],2),'S',[round(c) for c in C[-1][3]],flush=True)
    e.close()
