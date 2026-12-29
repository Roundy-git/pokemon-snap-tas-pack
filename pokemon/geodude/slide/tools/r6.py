from r4 import *
v=sys.argv[1]; P=eval('dict(%s)'%sys.argv[2]); e=Biz('r6'+v,secs=60); r=R(e,'Ga'); r.last=3750; r.wait(P.get('w',3806))
ap=r.fire(P['ap'],btn='A',tmin=P['ta'],tmax=3990); r.shots={ap+50:'/srv/bz/w/r6%s_1.png'%v,ap+200:'/srv/bz/w/r6%s_2.png'%v}
n=spin(r,ap+P['d2'],gap=P.get('gap',17)); e.save('/srv/bz/w/H%s.State'%v); pickle.dump((r.L,list(e.log),ap),open('/srv/bz/j/H%s.p'%v,'wb')); l=r.L[-1]; print(v,n,r.t(),r.th,l[1],[round(c) for c in l[2][2]],round(math.degrees(l[2][0])),flush=True)
q=[(l[0],[round(c) for c in p[2]],round(p[3],2),round(p[4],1)) for l in r.L for p in l[3] if p[0]==28 and l[0]>ap]; print(' sandslash',[x for i,x in enumerate(q) if i%12==0]); print(' items',[(l[0],[tuple(round(c) for c in p) for p in l[4]]) for l in r.L if l[0]>ap and l[4]][::14]); e.close()
