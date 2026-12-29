import sys; A=sys.argv[:]; sys.argv=['x','1','1','40','/dev/null']; part=int(A[1])
from fast import *
random.seed(part); base=[g for s,g in pickle.load(open('r1.p','rb'))[:25]+pickle.load(open('r2.p','rb'))[:25]]
QA=np.arange(.575,.645,.01); QB=np.arange(.47,.555,.01); cells=[(a,b) for a in QA for b in QB][part::4]; t0=time.time(); out={}
def mt(g,w):
    h=dict(g); f=lambda s: random.gauss(0,s*w)
    for k in random.sample(['s','lat','yaw','pit','tA','tB','C','tC'],random.randint(1,3)):
        if k=='s': h['s']=min(max(h['s']+f(40),0),arc[-1])
        elif k=='lat': h['lat']=min(max(h['lat']+f(15),-40),40)
        elif k in('yaw','pit'): h[k]+=f(.05)
        elif k in('tA','tB','tC'): q,l,a,t=h[k[1]]; h[k[1]]=(q,l,a,(t+f(4))%100)
        else: q,l,a,t=h['C']; h['C']=((q+f(.08))%.9999,min(max(l+f(200),0),1300),a,t)
    return h
per=68/len(cells)
for a,b in cells:
    t1=time.time(); top=(0,None)
    while time.time()-t1<per:
        g=dict(random.choice(base)); q,l,an,t=g['A']; g['A']=(a,0,0,t); q,l,an,t=g['B']; g['B']=(b,0,0,t)
        # re-aim by keeping direction to the A/B midpoint
        cur=fast(g)[1]; n=1500
        for i in range(n):
            h=mt(g,1-.85*i/n); f=fast(h)[1]
            if f>cur or random.random()<math.exp((f-cur)/(20*(1-i/n)+.4)): g,cur=h,f
        if cur>top[0]: top=(cur,g)
    out[(round(a,3),round(b,3))]=top
ks=list(out); r=oracle.prun([photo(out[k][1]) for k in ks],n=1)
pickle.dump({k:(out[k][0],x['score'],out[k][1]) for k,x in zip(ks,r)},open('tm%d.p'%part,'wb'))
