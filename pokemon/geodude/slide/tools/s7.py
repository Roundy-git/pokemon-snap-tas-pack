import sys; tags=sys.argv[1:]; sys.argv[1]='/srv/bz/j/p3N2.p'
exec(open('s5.py').read().split("if __name__")[0])
import struct,time
def photo_info(ph):
    v=struct.unpack('>6f',ph[8:32]); d=[v[i+3]-v[i] for i in range(3)]; g=[]
    for i in range(12):
        r=struct.unpack('>I5f',ph[0x20+24*i:0x38+24*i])
        if r[0]>>19==74: g.append(((r[0]>>13)&63,round(r[1],2),[round(c,1) for c in r[2:5]],round(r[5],3)))
    return dict(E=v[:3],yaw=math.atan2(d[0],d[2]),pit=math.asin(d[1]/20),g=g)
sys.path.insert(0,'/tmp/w/emu')
from oraclev import prun,setf
def slot0(ph):
    """slid geodude (z>-1000) in slot 0"""
    r=[ph[0x20+24*i:0x38+24*i] for i in range(12)]; i=next(i for i in range(12) if struct.unpack('>I',r[i][:4])[0]>>19==74 and struct.unpack('>f',r[i][16:20])[0]>-1000); r[0],r[i]=r[i],r[0]; return ph[:0x20]+b''.join(r)+ph[0x20+24*12:]
def aim(ph,E,y,p): return setf(ph,8,*E,E[0]+20*math.cos(p)*math.sin(y),E[1]+20*math.sin(p),E[2]+20*math.cos(p)*math.cos(y))
if __name__=='__main__':
  import struct
  J=[];K=[]
  for tg in tags:
    for t,ph,lg in pickle.load(open('/srv/bz/j/f1%s.p'%tg,'rb')):
        i=photo_info(ph); a=[g for g in i['g'] if g[2][2]<-1000]; b=[g for g in i['g'] if g[2][2]>-1000]
        if not a or not b or t%2==0 or not 5.5<b[0][3]<6.2: continue
        a,b=a[0],b[0]; sa=(a[0],a[1],*a[2],a[3],0); sb=(b[0],b[1],*b[2],b[3],0); S=set(); E=i['E']
        for sd in range(3):
            q=best(E,sa,sb,900,sd); y,p=q[2][3:]; S.add((q[0],y,p))
        ph0=slot0(ph); r=np.random.default_rng(1)
        top=sorted(S)[::-1]
        for v,y,p in top:
            J.append(aim(ph0,E,y,p)); K.append((tg,t,b[3],a[1],y,p,int(v)))
            for _ in range(25): yy,pp=y+.012*r.normal(),p+.012*r.normal(); J.append(aim(ph0,E,yy,pp)); K.append((tg,t,b[3],a[1],yy,pp,int(v)))
  t0=time.time() if 'time' in globals() else 0
  R=prun(J); Z={}
  for k,s in zip(K,R):
    q=(s['score'],s['clr'][0],s['clr'][1],s['tot'][0],s['pic'][0],round(k[4],4),round(k[5],4),k[6])
    if k[:4] not in Z or q>Z[k[:4]]: Z[k[:4]]=q
  for k in sorted(Z): print(k,Z[k])
  pickle.dump((K,[ (s['score'],s['clr'][:3],s['tot'][:3]) for s in R]),open('/tmp/w/s7.p','wb'))
