from g import *
def inv(a,b,cap=600):
    s=a
    for n in range(cap+1):
        if s==b: return n
        s=(s*0x343FD+0x269EC3)&0xffffffff
    return -1
def fob(e):
    for p in pokes(e):
        if p['id']==147 and abs(p['P'][0]+5568.9)<2: return p['obj']
def trace(e,ev,Tend,nm='',verbose=True,sv=None):
    """ev [(tick,btn)] ; returns calls [(T,n)], fixed [(T,'up'/'hid',a,yaw)]"""
    ev=sorted(ev); hold=0; ps=e.w(0x80040F40); C=[]; F=[]; ob=None; ph=None; lb=None
    while True:
        T=e.w(0x80040CF4)
        if T>=Tend: break
        if hold<=0 and ev and T>=ev[0][0]: b=ev.pop(0)[1]; hold=3
        e.step(b if hold>0 else ''); hold-=1
        s=e.w(0x80040F40); T=e.w(0x80040CF4)
        if s!=ps: C.append((T,inv(ps,s),hex(ps))); ps=s
        if e.n%2==0 and ob is None and T>7250: ob=fob(e)
        if ob:
            h=e.w(ob+0x50)&3
            if ph is not None and (h>0)!=(ph>0): F.append((T,'hid' if h else 'up',))
            ph=h
    return C,F,ob
if __name__=='__main__':
    k=int(sys.argv[1]); e=Biz('p%d'%k)
    V=[('a',[(6760,'C_Right'),(6900,'C_Left')]),('b',[(6800,'C_Right')]),('c',[(6760,'C_Right'),(6900,'C_Left'),(7000,'B')])][k]
    e.load('/srv/bz/w/n5.State'); C,F,ob=trace(e,V[1],7900); S=st(e); print(V,ob,'F',F,round(S['p'],4),round(S['lat'],2)); 
    print([c[:2] for c in C if c[0]<7000][:12],'...'); print([c[:2] for c in C if c[0]>=7000]); pickle.dump(C,open('nt%d.p'%k,'wb')); e.close()
