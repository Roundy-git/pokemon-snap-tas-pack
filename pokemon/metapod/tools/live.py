from ref import *
def names(b): return ' '.join(k for k,v in dict(A=0x8000,B=0x4000,Z=0x2000,R=0x10,C_Up=8,C_Down=4,C_Left=2,C_Right=1).items() if b&v)
class Live:
    """game with the simulator beside it. do(u): one planned step"""
    def __init__(s,tag,secs=110): s.e=Biz(tag,secs=secs); s.e.step(); s.load('H0')
    def load(s,n):
        s.e.load('/srv/st/%s.State'%n); s.e.c={}
        if n=='H0': s.S=Sim(); s.inp=pickle.load(open('/srv/st/H0.inp','rb')); s.odd=[]
        else: L,I,od=pickle.load(open('/srv/st/%s.p'%n,'rb')); s.S=replay(L); s.inp=list(I); s.odd=list(od)
        s.T=s.e.w(0x80040CF4)
    def save(s,n): s.e.save('/srv/st/%s.State'%n); pickle.dump((s.S.log,s.inp,s.odd),open('/srv/st/%s.p'%n,'wb'))
    def do(s,b,x=0,y=0):
        """one planned step; the same input is sent again when the game lagged"""
        for tr in range(6):
            s.e.step(names(b),x,y); s.inp.append((names(b),x,y)); c=raw(s.e); o=s.S.z; n=cpy(o); co.step(n,b,x,y); n2=cpy(n); co.step(n2,b,x,y)
            D=[abs(c['p']-z.m)*50+abs(c['eye'][1]-z.eye[1])*.05+max(abs(c['at'][i]-c['eye'][i]-z.at[i]+z.eye[i]) for i in range(3)) for z in (o,n,n2)]; m=int(np.argmin(D)); s.D=D[m]
            if m==0 and D[1]-D[0]<1e-5: m=1
            if m: break
            s.odd.append((len(s.S.log),0))
        for _ in range(m): s.S.step(b,x,y)
        if m!=1: s.odd.append((len(s.S.log),m))
        return m
    def err(s): c=raw(s.e); z=s.S.z; return c['p']-z.m,max(abs(c['eye'][i]-z.eye[i]) for i in range(3)),max(abs(c['at'][i]-z.at[i]) for i in range(3))
    def ms(s): return [(k+1,round(g['y'],1),round(s.S.m.y[k],1),s.S.m.s[k]) for k,g in enumerate(meta(s.e))]
if __name__=='__main__':
    o=pickle.load(open(sys.argv[3],'rb'))[int(sys.argv[4])]; g=Live('lv'+sys.argv[1],112); print(o[4]); log=o[-1]; t1=time.time()
    for i,u in enumerate(log):
        g.do(*u)
        if i%100==0 or g.err()[1]>.5 and i%50==0: print(i,'err',[round(x,5) for x in g.err()],g.ms(),g.odd[-3:],flush=True)
        if time.time()-t1>80: break
    print('end',g.err(),g.ms(),g.odd,g.S.ev); g.save(sys.argv[5]) if len(sys.argv)>5 else 0; g.e.close()
