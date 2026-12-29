# rescore + improve hand placed layouts with the fixed photo score (red dot, all frames, apple not included = upper value)
from evq import *
import sys
from multiprocessing import Pool
from base import gh,gt
def build(c,exact=1):
    ms=[dict(id=7,anim=a,time=near(a,t),pos=(p[0],gh(*p,1),p[1]),yaw=y%6.283185,pose=PS.get(a,0)) for p,y,(a,t) in zip(c['p'],c['y'],c['a'])]
    s,m=compose('valley',1,ms,c['eye']); prep(s); return s,m
def sc(c):
    s,m=build(c); return fast(s,c['eye'],at_of(c['eye'],*c['v']),m)
def pen(c):
    P=c['p']; return sum(max(0,110-math.dist(P[i],P[j]))*12 for i in range(4) for j in range(i))+sum(max(0,abs(gh(*p,1)-gh(*P[0],1))-60)*3 for p in P)
def job(a):
    f,k,mode,seed=a; q=pickle.load(open(f,'rb'))[k]; c=q[1] if isinstance(q[1],dict) else q[2]; c=dict(c); r0=sc(c); rg=random.Random(seed)
    # mode 'any': poses as found. mode 'app': all four noticing the same apple (what a lure really gives)
    if mode=='app': c['a']=[(9,float(x)) for x in (8,8,28,28)]
    ob=lambda c:(lambda r:(r.total-pen(c),r))(sc(c)); v,r=ob(c); b=(v,c,r); t0=time.time(); S=float(sys.argv[1])
    while time.time()-t0<S:
        f_=(time.time()-t0)/S; Te=90*(1-f_)**2+2; z=1-.9*f_; k_=dict(c); u=rg.random(); i=rg.randrange(4)
        if u<.35: k_['v']=(c['v'][0]+rg.gauss(0,.05*z),c['v'][1]+rg.gauss(0,.04*z))
        elif u<.75: k_['p']=list(c['p']); k_['p'][i]=(c['p'][i][0]+rg.gauss(0,25*z),c['p'][i][1]+rg.gauss(0,25*z))
        elif u<.88:
            k_['y']=list(c['y']); k_['y'][i]=c['y'][i]+rg.gauss(0,.5*z)
        else:
            k_['a']=list(c['a']); an,t=c['a'][i]; k_['a'][i]=(an,near(an,t+rg.gauss(0,8*z)))
        w,r=ob(k_)
        if w>=v or rg.random()<math.exp((w-v)/Te): c,v=k_,w
        if w>b[0]: b=(w,k_,r)
    return f.split('/')[-1],mode,'old layout now',r0.total,'best',b[2].total,round(b[0]),'size',b[2].size,b[2].posepts,b[2].same,list(b[2].clr)[:4],list(b[2].tot)[:4],b[1]['a'],[(round(x),round(z)) for x,z in b[1]['p']],[round(x) for x in b[1]['eye']]
W='/mnt/project-files/pokemon/squirtle/work/'
if __name__=='__main__':
    J=[(W+'c_p_P4_-1_31.p',0,'any',1),(W+'c_p_P4_-1_31.p',0,'app',2),(W+'c_p_Pa4_-1_32.p',1,'any',3),(W+'c_p_Pa4_-1_32.p',1,'app',4)]
    with Pool(4) as p:
        for r in p.imap(job,J): print(*r,flush=True)
