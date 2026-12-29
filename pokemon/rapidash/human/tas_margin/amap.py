from ph import *; from lab import lab
def reaim(b,y,p):
    E=struct.unpack('>6f',b[8:32])[:3]; return setf(b,8,*E,*(np.array(E)+20*np.array([math.sin(y)*math.cos(p),math.sin(p),math.cos(y)*math.cos(p)])))
if __name__=='__main__':
    W=[w for t in sys.argv[1:] for w in pickle.load(open('shf_%s.p'%t,'rb'))]
    # check: re-aimed record against the real photo at the same aim
    J=[];M=[]
    for v,ks,ev,s,R in W:
        by={}
        for kA,y,b in R: by.setdefault(kA,[]).append(b)
        for kA,B in by.items():
            for b in B[1:]: ya,pi,N=lab(b); J+=[b,reaim(B[0],ya,pi)]; M.append((v,kA,ya))
    O=prun(J,n=4); d=[(O[2*i+1]['score']-O[2*i]['score']) for i in range(len(M))]; print('re-aimed minus real',sorted(d))
