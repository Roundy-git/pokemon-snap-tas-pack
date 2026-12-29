from sl import *
import bisect
ph,lg=pickle.load(open('/tmp/w/bz/neut_0.p','rb')); p=ph['none']; L=[l for l in lg['none']]
def view(E): d=[E[i+3]-E[i] for i in range(3)]; return math.atan2(d[0],d[2]),math.asin(d[1]/20)
R=[]
for l in L[-70:]:
    y,q=view(l[2]); R.append((l[2][0],l[2][:3],y,q))
R=[r for i,r in enumerate(R) if i==0 or r[0]>R[i-1][0]+.3]
for r in R[::5]: print(round(r[0],2),round(math.degrees(r[2]),3),round(math.degrees(r[3]),3),end=' | ')
print()
def at(x):
    i=bisect.bisect([r[0] for r in R],x)-1; i=max(0,min(len(R)-2,i)); a,b=R[i],R[i+1]; k=(x-a[0])/(b[0]-a[0]); return tuple(a[1][j]+k*(b[1][j]-a[1][j]) for j in range(3)),a[2]+k*(b[2]-a[2]),a[3]+k*(b[3]-a[3])
def look(E,y,p): return tuple(E[i]+20*c for i,c in enumerate((math.cos(p)*math.sin(y),math.sin(p),math.cos(p)*math.cos(y))))
def shot(x,dy,pit,t): E,y,_=at(x); return setpk(setf(p,8,*E,*look(E,y+math.radians(dy),math.radians(pit))),K,t=float(t))
K=[k for k in range(12) if struct.unpack('>I',p[0x20+24*k:0x24+24*k])[0]>>19==143][0]
def best(a): j=a['tot'].index(max(a['tot'])); return a['score'],a['clr'][j],a['tot'][j]
