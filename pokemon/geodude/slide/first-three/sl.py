from st import *
class R1(RT): ev=1
tag,st,n0,n1=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); e=Biz('sl'+tag,secs=80); r=RT(e,st); r.last=0; t1=T(e)
settle(r); face(r,GW[1]); r.am=A2(); th=r.fire(GW[1],btn='B',tmin=t1,tmax=t1+120,tol=.012)
r.__class__=R1; hold(r,th+n0); n=len(r.L); K=[]
def ex():
    o={hex(q['o'])[-4:]:q['o'] for q in objs(e) if q['id'] in (27,74)}; O=[]
    for k in ('d068','9bd8'):
        u=e.w(o[k]+0x58); O.append(([e.rf(u+0x100+4*i) for i in range(3)],e.w(u+8)>>16,e.rf(u+0x58),e.w(u+0x8c)))
    return O
while r.t()<th+n1: r.st(); K.append((T(e)-th,[p[2] for p in r.L[-1][3] if p[1][-4:] in('d068','9bd8')],ex()))
for t,P,((c1,f1,r1,p1),(c2,f2,r2,p2)) in K: 
    g,s=P if P[0][0]>P[1][0] or 1 else P; print(t,'G',[round(v,1) for v in g],'off',[round(c1[i]-g[i],1) for i in range(3)],hex(f1),hex(p1),r1,'S',[round(v,1) for v in s],'off',[round(c2[i]-s[i],1) for i in range(3)],hex(f2),hex(p2),r2,'gap %.1f'%(math.dist(c1,c2)-r1-r2))
e.close(); sys.exit()
for l in r.L[n:]:
    q={p[1][-4:]:p for p in l[3]}; a,b=q['d068'],q['9bd8']; d=math.dist((a[2][0],a[2][1]+84.5,a[2][2]),(b[2][0],b[2][1]+55,b[2][2])); print(l[0]-th,'G %.1f %.1f %.1f'%tuple(a[2]),hex(a[5]),'S %.1f %.1f %.1f'%tuple(b[2]),hex(b[5]),'gap %.1f'%(d-158),'m %.3f'%l[1][1])
e.close()
