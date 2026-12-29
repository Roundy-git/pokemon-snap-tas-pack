from n2 import *
class Sp:
    """keeps turning the view with C presses (cart barely moves); throws as the view sweeps past the target"""
    def __init__(s,r,ks=('C_Right','C_Left'),gap=17): s.r=r; s.ks=ks; s.i=0; s.n=r.t()+15; s.c=-99; s.gap=gap; s.bt=0; s.ph=None
    def step(s,want=None,tmin=0,want_btn='B'):
        r=s.r; t=r.t(); b=''
        if t>=s.n: s.i+=1; s.n=t+s.gap; s.c=t
        if t<s.c+4: b=s.ks[(s.i-1)%2]
        h=ang(r.e)[0]; f=False
        if want is not None and t>=tmin and t>=r.last+45 and s.ph is not None and .03<abs(wrap(h-s.ph))<.5 and abs(wrap(h-want))<.25 and wrap(h+wrap(h-s.ph)*.7-want)*wrap(s.ph-want)<=0: r.last=t; s.bt=4; s.btn=want_btn; f=True; r.th.append((t,round(math.degrees(h),1),round(math.degrees(want),1)))
        if s.bt>0 and t<r.last+4: b=(b+' '+s.btn).strip()
        s.ph=h; r.st(b); return f
def bear(r,W): E=ang(r.e)[2]; return math.atan2(W[0]-E[0],W[2]-E[2])
if __name__=='__main__':
    v=sys.argv[1]; st=sys.argv[2]; TR=eval(sys.argv[3]); e=Biz('p2'+v,secs=68); t0=time.time(); ap=4146
    for i,P in enumerate(TR):
        if time.time()-t0>40: break
        r=R(e,st); sp=Sp(r)
        while not sp.step(bear(r,P['S'])+math.radians(P.get('o1',0)),ap+P['ts']): pass
        s=r.last; cs=cart(e)[1:]
        while not sp.step(bear(r,WB)+math.radians(P.get('o2',0)),s+P.get('d',46)): 
            if r.t()>s+120: break
        b=r.last; cb=cart(e)[1:]; hit=None; C=[]
        while r.t()<b+190:
            g,q=P2(e); C.append((r.t(),g['p'],coll(e,g['o']),q['p'],coll(e,q['o']),q['t'],g['yaw'],g['t'],cart(e)[1:],ang(e)[2] if cam(e) else None))
            if hit is None and abs(g['p'][0]-5240.8)>1: hit=r.t()
            if r.t()>b+52 and hit is None: break
            sp.step()
        pickle.dump((P,r.L,list(e.log),C,s,b,hit),open('/srv/bz/j/n2p%s%d.p'%(v,i),'wb'))
        print(v,i,P,'throws',r.th,'cart',[round(x,3) for x in cs+cb],'now',[round(x,3) for x in cart(e)[1:]],end=' '); I=[(l[0],[tuple(round(c) for c in p) for p in l[4]][-1:]) for l in r.L if s+4<l[0]<s+34 and l[4]][::8]
        if hit is None: print('miss',I,flush=True); continue
        m=[(c[0],c[1]) for c in C if c[0]>hit+16]; sl=sum(1 for a,b2 in zip(m,m[1:]) if math.dist(a[1],b2[1])>1); print('hit',hit,'moving',sl,'end',[round(c) for c in m[-1][1]],round(C[-1][6],2),'S',[round(c) for c in C[2][3]],I,flush=True)
    e.close()
