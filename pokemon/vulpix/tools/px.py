import sys; sys.argv=['ring.py','1','1','W','1']
exec(open('/srv/v/ring.py').read().rsplit("if __name__=='__main__'",1)[0])
r=pickle.load(open('/srv/v/ring_W_4.p','rb')); st=dict(max(r,key=lambda q:q[0])[1]); v,rr=obj(st,*build(st)); print(v,rr.total,list(rr.clr)[:3],list(rr.tot)[:3])
far=(st['p'][2][0]+3000,st['p'][2][1]+3000)
for a in [(7,30.),(5,0.),(4,20.),(6,20.),(3,8.),(0,8.),(2,8.)]:
    print(a,end=' ')
    for d in (260,300,340,380,420,500):
        o=[]
        for yaw in np.arange(0,6.28,.785):
            k=dict(st); e=k['eye']; c=(e[0]+d*math.sin(1.55),e[2]+d*math.cos(1.55)); k['p']=[c,far,far]; k['a']=[a,(7,30.),(7,30.)]; k['y']=[yaw,0,0]; k['v']=angles(e,(c[0],gh(*c)+30,c[1])); s,m=build(k); q=fast(s,k['eye'],at_of(k['eye'],*k['v']),m); o.append(q.clr[0])
        print(d,round(np.mean(o)),min(o),max(o),end=' | ')
    print()
