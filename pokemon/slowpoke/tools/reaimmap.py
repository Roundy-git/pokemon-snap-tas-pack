import sys,pickle,math; sys.path[:0]=['/tmp/w','/tmp/w/emu','/srv/bz/s']
from oracle import *
def vw(p): q=struct.unpack('>6f',p[8:32]); d=[q[i+3]-q[i] for i in range(3)]; return math.atan2(d[0],d[2]),math.asin(max(-1,min(1,d[1]/20)))
def reaim(p,y,pi): E=struct.unpack('>3f',p[8:20]); return setf(p,20,E[0]+20*math.cos(pi)*math.sin(y),E[1]+20*math.sin(pi),E[2]+20*math.cos(pi)*math.cos(y))
if __name__=='__main__':
    J=[];I=[]
    for f in sys.argv[2:]:
        for t,s,er,p,l in pickle.load(open(f+'.sh','rb')):
            y,pi=vw(p)
            for a in range(-6,7):
                for b in range(-4,5): J.append(reaim(p,y+a*.015,pi+b*.015)); I.append((f,t,a*.015,b*.015))
    n=int(sys.argv[1]); R=prun(J,n=n); D={}
    for i,z in zip(I,R): D.setdefault(i[:2],[]).append((z['score'],i[2],i[3],z['clr'][0],z['tot'][0]))
    for k,v in D.items(): b=max(v); g=[q for q in v if q[0]>=4400]; print(k,'best',b,'n4400',len(g),'n4300',sum(q[0]>=4300 for q in v),'centre of 4400',(round(sum(q[1] for q in g)/len(g),3),round(sum(q[2] for q in g)/len(g),3)) if g else None)
