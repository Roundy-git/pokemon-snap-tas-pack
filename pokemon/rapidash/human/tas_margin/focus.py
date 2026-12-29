# when does the cursor lock onto a Rapidash? distance of the aim line from each one, against the stored flag
import pickle,glob,struct,math,numpy as np
from lab import lab
B=set()
for d in pickle.load(open('rule3.p','rb')): B.add(d['b'])
for f in glob.glob('land_*.p'): B|=set(pickle.load(open(f,'rb'))[1])
for f in glob.glob('as_?.p')+glob.glob('nom_?.p')+['as_b1.p']: B|={r[2] for r in pickle.load(open(f,'rb'))[0]}
for f in glob.glob('sh[fm]_*.p'):
    for w in pickle.load(open(f,'rb')): B|={r[2] for r in w[4]}
D=[]
for b in B:
    if struct.unpack('>I',b[0x20:0x24])[0]>>19!=78: continue
    ya,pi,N=lab(b)
    if len(N)<2: continue
    E=np.array(struct.unpack('>3f',b[8:20])); f=np.array([math.sin(ya)*math.cos(pi),math.sin(pi),math.cos(ya)*math.cos(pi)]); q=[]
    for k in range(len(N)):
        l=struct.unpack('>I5f',b[0x20+24*k:0x38+24*k]); v=np.array(l[2:5])-E; h=np.array([f[0],f[2]])/math.hypot(f[0],f[2]); along=v[0]*h[0]+v[2]*h[1]; side=v[0]*h[1]-v[2]*h[0]; hy=along*math.tan(pi)-v[1]
        q.append((side,hy,along,l[1],l[0]>>13&63))
    D.append((struct.unpack('>I',b[:4])[0]>>16&0x20>0,N,q))
print(len(D),'locked',sum(d[0] for d in D))
if __name__=='__main__':
    # locked: side distance of the first listed
    s=np.array([d[2][0][0] for d in D if d[0]]); h=np.array([d[2][0][1] for d in D if d[0]]); print('locked: side range of locked one',np.percentile(s,[0,2,10,50,90,98,100]).round(),'height',np.percentile(h,[0,5,50,95,100]).round())
    for lo in range(-140,141,20):
        a=[(d[0] and abs(d[2][0][0]-q[0])<1e-6) for d in D for q in d[2] if lo<=q[0]<lo+20 and q[4]==5]
        if a: print('side %+d..%+d: locked on it %d of %d'%(lo,lo+20,sum(a),len(a)))
    u=[min(abs(q[0]) for q in d[2]) for d in D if not d[0]]; print('not locked: nearest side',np.percentile(u,[0,5,20,50]).round())
