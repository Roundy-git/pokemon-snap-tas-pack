from sl import *
import glob
hx=.0003125;hy=.0001875; P=[];Kk=[];seen=set(); M={}
def view(E): d=[E[i+3]-E[i] for i in range(3)]; return math.atan2(d[0],d[2]),math.asin(d[1]/20)
def look(E,y,p): return tuple(E[i]+20*c for i,c in enumerate((math.cos(p)*math.sin(y),math.sin(p),math.cos(p)*math.cos(y))))
for f in sys.argv[1:]:
    m,ph=pickle.load(open(f,'rb')); i=f.split('_')[-1][0]
    for k,p in ph.items():
        E=struct.unpack('>6f',p[8:32]); y,q=view(E); key=(round(E[0],3),round(y/hx%1,2),round(q/hy%1,2)); M[i,k]=m[k]
        if key in seen: continue
        seen.add(key); Y=-42.885+.0465*(E[0]-358.98)-3.265-.0625*(E[0]-358.98); print(i,k,round(E[0],2),'target yaw',round(Y,3))
        for a in range(math.ceil((y-math.radians(Y+.13))/hx),math.floor((y-math.radians(Y-.13))/hx)+1):
            for b in range(math.ceil((q-math.radians(.80))/hy),math.floor((q-math.radians(.735))/hy)+1): P.append(setf(p,20,*look(E,y-a*hx,q-b*hy))); Kk.append((i,k,a,b))
r=prun(P); H=[]
for a,k in zip(r,Kk):
    j=a['tot'].index(max(a['tot'])); H.append((a['score'],round(a['clr'][j]/a['tot'][j],4),a['clr'][j],a['tot'][j],k))
H.sort(reverse=True); print(len(P),H[:10]); pickle.dump((H,M),open('/tmp/w/bz/b1h.p','wb'))
