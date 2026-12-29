import sys,pickle,math,numpy as np; sys.path.insert(0,'/tmp/w')
A=pickle.load(open('/tmp/w/rail.p','rb')); P=np.array([a[0] for a in A]); Q=np.array([a[1] for a in A])
Y=lambda p:float(np.interp(p,P,Q[:,1])); X=lambda p:float(np.interp(p,P,Q[:,0])); Zz=lambda p:float(np.interp(p,P,Q[:,2]))
bobf=lambda T:40*math.sin(2*math.pi*(T-1.06)/240)
if __name__=='__main__':
    for S in pickle.load(open('/srv/bz/j/a1.p','rb'))[::25]:
        p=S['p']-3
        if .45<p<.75: print(S['T'],round(p,4),[round(a-b,2) for a,b in zip(S['eye'],(X(p),Y(p),Zz(p)))],round(bobf(S['T']),2))
