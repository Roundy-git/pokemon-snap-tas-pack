from al import *
def mk(P,y,p):
    f=struct.unpack('>6f',P[8:32]); E=np.array(f[:3]); d=20*np.array([math.cos(p)*math.sin(y),math.sin(p),math.cos(p)*math.cos(y)]); return oracle.setf(P,8,*E,*(E+d))
if __name__=='__main__':
    for f,i in eval(sys.argv[1]):
        r=pickle.load(open(f,'rb'))[i]; P=r[3]; E,y0,p0=view(P)
        y,p=r[5][1:3]; w=.04; best=(0,)
        for it in range(3):
            A=[(y+w*a/4,p+w*b/4) for a in range(-4,5) for b in range(-4,5)]; O=oracle.prun([mk(P,*a) for a in A],n=4)
            if it==0: print('check',oracle.prun([mk(P,y0,p0)],n=1)[0]['score'])
            for a,o in zip(A,O):
                if o['score']>best[0]: best=(o['score'],*a,o['clr'][:4],o['tot'][:4],o['same'])
            y,p=best[1:3]; w*=.35
        print(f,i,r[0],r[4],best,'orig',(round(y0,4),round(p0,4)),flush=True)
