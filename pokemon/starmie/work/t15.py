from B import *
import pickle,time
from sq9 import seqof
from t12 import BB
from t5 import spin
import numpy as np
def ride(e,P,rs,off,upto=330,watch=True):
    """off: set of step indexes (after unpause) without R. returns log"""
    e.load('/srv/bz/w/M8000.State'); q=seqof(P,rs); base=68+P; log=[]; x1=None
    for i in range(base+1200):
        j=i-base; x=q[i] if i<base else ('R' if j>=rs and j not in off else '',0,0); e.step(*x)
        if j>rs+60:
            c=cart(e); s={k[1]:v for k,v in stars(e).items() if k[0]==121}; log.append((j,c,s))
            if x1 is None and s.get(1,{}).get('fl')==0: x1=c['T']
            if x1 and c['T']>=x1+upto: break
    return log
def exits(log):
    ex={}; pr=None
    for j,c,s in log:
        for k in(1,2,3):
            if k in s and s[k]['fl']==0 and k not in ex: ex[k]=(j,c['T'],pr and pr['seed'],s[k]['yaw'])
        pr=c
    return ex
if __name__=='__main__':
    w=int(sys.argv[1]); Z=pickle.load(open('t14.p','rb')); pick=[Z[0],Z[2],Z[3],Z[5]][w]; b,(P,r,j,gp,sp,k0)=pick
    ex=BB[P][0]; e=Biz('t15_%d'%w,secs=112); e.step()
    base=68+P[0]; J={k:ex[k][4]-base for k in(1,2,3)}   # step index at exits when R is held
    off=set(range(J[2]-r-1,J[2]-1))|set(range(J[3]-1-j,J[3]-1))|set(range(J[3]+3,2000))
    l=ride(e,P[0],P[1],off); e.close(); x=exits(l); pickle.dump((pick,l,off),open('t15_%d.p'%w,'wb'))
    wr=lambda a:(a+np.pi)%(2*np.pi)-np.pi
    print(P,r,j,'J',J,'got',{k:(v[0],v[1]) for k,v in x.items()},'yaw err',[round(float(min(abs(wr(x[k][3]-sp[k-1][1]-m*sp[k-1][0])) for m in(0,1))),4) for k in x],'want k',b[1],'eye x',b[2][0])
    T3=x[3][1]; print([(c['T']-T3,round(c['eye'][0]),round(c['lat'],2),[(k,s[k]['anim'],round(s[k]['at'],1)) for k in s]) for jj,c,s in l if c['T']-T3 in(b[1]-1,b[1],b[1]+1)])
