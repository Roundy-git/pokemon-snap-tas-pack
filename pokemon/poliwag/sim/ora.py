from S import *; import oracle
P0=open('/srv/bz/w/pw.csv.photos','rb').read()[:0x3a0]
W0={0:0x01e00034,1:0x01e02035,2:0x01e04036}
def photo(v,anim=2):
    x=np.zeros(3); f=v[0]; a=np.array([np.interp(f,q,c) for c in (r0[0],r0[1],r1[0],r1[1])]); X=a[0]+(a[2]-a[0])*v[1]; Z=a[1]+(a[3]-a[1])*v[1]
    E=np.array([X,v[2],Z])-O; d=20*np.array([math.cos(v[4])*math.sin(v[3]),math.sin(v[4]),math.cos(v[4])*math.cos(v[3])])
    p=oracle.setf(P0,8,*E,*(E+d)); rec=[(W0[anim],round(v[8]*2)/2,v[6]-O[0],12.,v[7]-O[2],v[9]%6.28318)]
    for j in range(3): i=int(v[10+3*j]); rec.append((W0[0],round(v[11+3*j]*2)/2,PTS[j][i][0]-O[0],0.,PTS[j][i][1]-O[2],v[12+3*j]%6.28318))
    for i in range(12):
        b=struct.pack('>I5f',*rec[i]) if i<4 else struct.pack('>I5f',0xfff80000,0,0,0,0,0)
        p=p[:0x20+24*i]+b+p[0x38+24*i:]
    return p
if __name__=='__main__':
    R=[]
    for f in sys.argv[1:]: R+=pickle.load(open(f,'rb'))
    R.sort(key=lambda a:-a[0]); R=R[:12]
    for (s,v),r in zip(R,oracle.prun([photo(v) for _,v in R])): print(round(s),r['score'],r['same'],r['clr'][:4],r['tot'][:4],sc(v)[1][:,3].tolist())
