# bl.py tag state delays... : ball at G1 at several delays, report where G1 ends and how the shrew's centre moved
from st import *
tag,st=sys.argv[1:3]; e=Biz('bl'+tag,secs=95); T0=time.time(); g=int(sys.argv[4]) if len(sys.argv)>4 else 1; GS={0:('abe8','5eb0'),1:('d068','9bd8'),2:('f4e8','7d58')}[g]
for i,dl in enumerate(eval(sys.argv[3])):
    if time.time()-T0>72: break
    r=RT(e,st); r.last=0; e.log=[]; t1=T(e); settle(r); face(r,GW[g]); r.am=A2()
    if dl>60: hold(r,t1+dl-22); settle(r); r.am=A2()
    th=r.fire(GW[g],btn='B',tmin=t1+dl,tmax=t1+dl+90,tol=.012); hold(r,th+85); O=[]
    while r.t()<th+185:
        r.st(); q={hex(z['o'])[-4:]:z for z in objs(e) if z['id'] in (27,74)}; O.append((r.t()-th,q[GS[0]]['p'],q[GS[1]]['p'],e.rf(e.w(q[GS[1]]['o']+0x58)+0x104)-q[GS[1]]['p'][1]))
    land=[o for o in O if o[1][1]<115]; e.save('/srv/bz/w/B%s%d.State'%(tag,i)); pickle.dump((list(e.log),r.L),open('/srv/bz/j/B%s%d.p'%(tag,i),'wb'))
    print('end',tag,dl,'th',th-t1,'G end',[round(v) for v in O[-1][1]],'S',[round(v) for v in O[-1][2]],'m %.3f'%cart(e)[1],'shrew centre',[round(o[3]) for o in O[15:90:5]],'G path',[(round(o[1][0]),round(o[1][2])) for o in O[15::14]],flush=True)
e.close()
