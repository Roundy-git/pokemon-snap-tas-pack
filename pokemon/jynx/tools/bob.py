import pickle,numpy as np
D=[]
for t in('rl0','a1','b1','b2','b3'):
    A=[a for a in pickle.load(open('/tmp/w/%s.p'%t,'rb')) if a[0]==3 and .45<a[1]<.8]; D.append(np.array([(a[1],a[5],a[3][1]) for a in A]))
P,Q,Y=np.concatenate(D).T; print(len(P))
def mod(w,h=1,full=0):
    k=np.clip(((P-.45)/.01),0,34.999); i=k.astype(int); f=k-i; M=np.zeros((len(P),36+2*h)); M[range(len(P)),i]=1-f; M[range(len(P)),i+1]=f
    for j in range(h): M[:,36+2*j]=np.sin((j+1)*w*Q); M[:,37+2*j]=np.cos((j+1)*w*Q)
    c,*_=np.linalg.lstsq(M,Y,rcond=None); r=M@c-Y; return (np.abs(r).max(),(r**2).mean()**.5,c) if full else (r**2).mean()**.5
b=min((mod(w),w) for w in np.linspace(.005,.15,500)); b=min((mod(w),w) for w in np.linspace(b[1]-.0003,b[1]+.0003,61)); print(b,2*np.pi/b[1])
m=mod(b[1],1,1); print(m[0],np.hypot(*m[2][36:38]),m[2][:36:3].round())
w=2*np.pi/240; s,c=m[2][36:38]; ph=np.arctan2(c,s); print('bob=40*sin(2pi*(tick+%.2f)/240)'%(ph/w))
A=[a for a in pickle.load(open('/tmp/w/rl0.p','rb')) if a[0]==3 and .45<a[1]<.95]; pickle.dump([(a[1],[a[3][0],a[3][1]-40*np.sin(w*a[5]+ph),a[3][2]]) for a in A],open('/tmp/w/rail.p','wb'))
