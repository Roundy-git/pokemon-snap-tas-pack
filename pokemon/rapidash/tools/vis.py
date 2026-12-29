from rs import *
from multiprocessing import Pool
# best clear px (and total) of f1 (island spots) / f2 seen from the rail, no runners
L.setminp(1); L.setmind(0.)
iz,ix=np.nonzero(OK); sel=np.arange(0,len(iz),23); I=np.array([[xs[ix[k]],zs[iz[k]]] for k in sel],float)
def f(i):
    out=[]
    for lat in (-1,0,1):
        q=np.full(25,-1.); q[0]=i; q[1]=lat; E=eye(q)
        for m,spots in ((3,I),(4,np.array([[3427.05,261.99]]))):
            b=(0,)
            for s in spots:
                for an in (A0[5]+32,A0[4]+64):
                    if m==4 and an!=A0[5]+32: pass
                    q[8+4*3]=q[8+4*4]=-1; o=5+4*m; q[o:o+2]=s; q[o+2]=math.atan2(E[0]-s[0],E[2]-s[1])+1.3; q[o+3]=an
                    y=pos(q,m)[1]; q[3]=math.atan2(s[0]-E[0],s[1]-E[2]); q[4]=math.atan2(y+130-E[1],math.hypot(s[0]-E[0],s[1]-E[2]))
                    w=score(m,q)[2][m]; c=int(w[3])
                    if c>b[0]: b=(c,int(w[2]),s.tolist(),round(math.hypot(*(s-E[[0,2]]))),round(q[3],2),round(q[4],2))
            out.append((m,lat,b))
    return i,out
if __name__=='__main__':
    for i,o in Pool(4).map(f,range(0,399,14)):
        print('p%.2f'%PR[i],*['%s%+d:%s'%('f1' if m==3 else 'f2',l,b) for m,l,b in o if b[0]])
