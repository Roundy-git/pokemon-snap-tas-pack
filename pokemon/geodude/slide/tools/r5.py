from r4 import *
v=sys.argv[1]; P=eval('dict(%s)'%sys.argv[2]); e=Biz('r5'+v,secs=66); r=R(e,'W0'); r.wait(3380)
a=r.fire(WA,tmin=P['t0'],tmax=P['t0']+60); b=r.fire(WB,tmax=a+90); r.shots={b+170:'/srv/bz/w/r5%s_1.png'%v}
n=spin(r,b+P['d1']); e.save('/srv/bz/w/G%s.State'%v); pickle.dump((r.L,list(e.log),a,b),open('/srv/bz/j/G%s.p'%v,'wb')); l=r.L[-1]; print(v,n,r.t(),r.th,l[1],[round(c) for c in l[2][2]],round(math.degrees(l[2][0])),flush=True); r.ev()
q=[(l[0],[round(c) for c in p[2]],round(p[3],2),round(p[4],1)) for l in r.L for p in l[3] if p[0]==28 and l[0]>a+100]; print(' sandslash',[x for i,x in enumerate(q) if i%10==0]); e.close()
