from r2 import *
def spin(r,t,ks=('C_Left','C_Right'),gap=17):
    i=0
    while r.t()<t-gap: r.c(ks[i%2]); r.wait(r.t()+gap-4); i+=1
    if i%2: r.c(ks[1]); r.wait(r.t()+gap)
    return i
if __name__=='__main__':
    v=sys.argv[1]; P=eval('dict(%s)'%sys.argv[2]); e=Biz('r4'+v,secs=70); r=R(e,'W1'); t0=time.time()
    a=r.fire(WB,tmin=P['t0'],tmax=P['t0']+90); b=r.fire(WA); 
    n=spin(r,b+P['d1']); ap=r.fire(P['ap'],btn='A'); r.shots={ap+60:'/srv/bz/w/r4%s_1.png'%v,ap+150:'/srv/bz/w/r4%s_2.png'%v}
    n2=spin(r,ap+P['d2'],gap=P.get('gap',17)); print(v,n,n2,r.th,[(l[0],round(l[1][1],3)) for l in r.L if l[0]%60<1][::2]); r.ev()
    q=[(l[0],[round(c) for c in p[2]],round(p[3],2),round(p[4],1)) for l in r.L for p in l[3] if p[0]==28]; print(' sandslash',[x for i,x in enumerate(q) if i%24==0]); print(' items',[(l[0],[tuple(round(c) for c in p) for p in l[4]]) for l in r.L if l[0]>ap and l[4]][::8]); pickle.dump((r.L,e.log),open('/srv/bz/j/r4%s.p'%v,'wb')); e.close()
