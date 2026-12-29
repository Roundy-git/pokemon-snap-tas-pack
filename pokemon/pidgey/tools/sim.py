import sys,os,math,pickle,struct,random,time; sys.path.insert(0,'/tmp/w/emu'); os.environ['ARP_SKIP']='1'
from oracle import *
T=pickle.load(open('/tmp/w/tr.p','rb')); TAB={}
for k,r in T.items():
    d={}; last=0
    for i,(t,P,Y,a,h) in enumerate(r):
        if i+1<len(r) and r[i+1][0]>t:
            dx,dz=r[i+1][1][0]-P[0],r[i+1][1][2]-P[2]
            if abs(dx)+abs(dz)>1e-3: last=math.atan2(dx,dz)
        d[t]=(P,last%(2*math.pi),a,h)
    TAB[k]=d
base=sv[0x1e80:0x1e80+0x3a0]
W={0:0x800000,1:0x802000,2:0x804001,3:0x806000}
def photo(cam,yaw,pit,pk,b=base):
    """pk: list of (which,ticks,dy)"""
    d=(20*math.cos(pit)*math.sin(yaw),20*math.sin(pit),20*math.cos(pit)*math.cos(yaw))
    p=setf(b,8,*cam,*[cam[i]+d[i] for i in range(3)])
    for i,(k,t,dy) in enumerate(pk):
        P,Y,a,h=TAB[k][t]; p=p[:0x20+24*i]+struct.pack('>I',W[h])+p[0x24+24*i:]; p=setpk(p,i,P[0],P[1]+dy,P[2],Y,a)
    return p
def near(k,z,lo=200): return min((t for t in TAB[k] if t>lo and TAB[k][t][3]==1),key=lambda t:abs(TAB[k][t][0][2]-z))
if __name__=='__main__':
    tc=near('c',-1156.43); ta=near('a',-1560.8); te=870+18
    for k,t in(('c',tc),('a',ta),('e',te)): print(k,t,TAB[k][t])
    E=(150,220,-1023.56); v=(152.9427-150,229.0889-220,-1041.13465+1023.56384); y=math.atan2(v[0],v[2]); p=math.asin(v[1]/20)
    P=photo(E,y,p,[('a',ta,0),('c',tc,0),('e',te,0)]); 
    t0=time.time(); R=prun([P]*400+[base]*400); print(time.time()-t0,R[0],R[-1])
