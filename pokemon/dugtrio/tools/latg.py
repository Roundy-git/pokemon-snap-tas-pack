# score every aim on the stick's grid for each schedule. args: shot files. photo bytes from the real shot, only the look direction changes
import sys,glob; from fast import *; from dg import *; from multiprocessing import Pool; import collections
D={}
for f in sys.argv[1:]:
    for r in pickle.load(open(f,'rb')):
        if r[4]:
            l=[a for a in r[2] if a[0]==171][0]; key=tuple(round(x,2) for x in l[6]); D.setdefault(key,(l[1],l[2],r))
print(len(D)); J=[]
for k,(y,p,r) in D.items():
    E=struct.unpack('>3f',r[4][8:0x14]); y0=math.atan2(1137-E[0],1462.78-E[2])-.0070; n0=round((y0-y)/6.25e-4)
    for n in range(n0-3,n0+4):
        for m in range(-190,90):
            Y=y+n*6.25e-4; P=p+m*3.75e-4
            if -.075<P<.028: J.append((k,Y,P,setf(r[4],8,*E,E[0]+20*math.cos(P)*math.sin(Y),E[1]+20*math.sin(P),E[2]+20*math.cos(P)*math.cos(Y))))
def ff(p):
    return score(feval(p[0],p[1],p[2],K0),0)[1]
K0=min(ANK[0],key=lambda k:abs(KEYS[k][1]-5.85)); print('key',KEYS[K0])
with Pool(4) as P_: F=P_.map(ff,[(struct.unpack('>3f',j[3][8:0x14]),j[1],j[2]) for j in J],chunksize=100)
I=sorted(range(len(J)),key=lambda i:-F[i])[:4200]; print(len(J),'kept',len(I),'cut',F[I[-1]]); J=[J[i] for i in I]
q=prun([j[3] for j in J]); o=sorted(zip([x['score'] for x in q],range(len(J))),reverse=True)
print(len(J),sorted(collections.Counter(x['score'] for x in q).items())[-5:])
B=[(s,D[J[i][0]][2][5],J[i][0],J[i][1],J[i][2]) for s,i in o if s>=4900]
for s,i in o[:14]: print(s,J[i][0],round(J[i][1],5),round(J[i][2],5),q[i]['clr'][:4],q[i]['tot'][:4])
pickle.dump([(s,)+J[i][:3]+(D[J[i][0]][2][0],) for s,i in o[:200] if s>=4890],open('/tmp/w/lats.p','wb'))

T_=[(s,J[i]) for s,i in o if s>=4900]; V=[]
for s,j in T_:
    E=struct.unpack('>3f',j[3][8:0x14])
    for dy,dp in((0,0),(8e-6,0),(-8e-6,0),(0,8e-6),(0,-8e-6)):
        Y=j[1]+dy;P=j[2]+dp; V.append(setf(j[3],8,*E,E[0]+20*math.cos(P)*math.sin(Y),E[1]+20*math.sin(P),E[2]+20*math.cos(P)*math.cos(Y)))
q=prun(V); out=[]
for a,(s,j) in enumerate(T_):
    z=[x['score'] for x in q[5*a:5*a+5]]; r=D[j[0]][2]; out.append((sum(z)/5,z,j[0],j[1],j[2],r)); print(z,j[0],round(j[1],6),round(j[2],6),q[5*a]['clr'][:4],q[5*a]['tot'][:4])
pickle.dump(out,open('/tmp/w/rob.p','wb'))
