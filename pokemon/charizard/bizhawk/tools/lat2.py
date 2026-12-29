from ver import *; import struct
TX,TY=0.0003125*180/np.pi,0.0001875*180/np.pi
def rot(p,ux,uy):
    E=np.array(struct.unpack('>3f',p[8:20])); A=np.array(struct.unpack('>3f',p[20:32])); d=A-E; R=np.linalg.norm(d); y=np.arctan2(d[0],d[2])-np.radians(ux*TX); q=np.arcsin(d[1]/R)+np.radians(uy*TY)
    return O.setf(p,20,*(E+R*np.array([np.sin(y)*np.cos(q),np.sin(q),np.cos(y)*np.cos(q)])))
if __name__=='__main__':
    run,nA,N=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); p=pickle.load(open('/srv/bz/w/base_%s.p'%run,'rb'))[nA]; E=np.array(struct.unpack('>3f',p[8:20])); A=np.array(struct.unpack('>3f',p[20:32])); d=A-E
    y=np.degrees(np.arctan2(d[0],d[2])); q=np.degrees(np.arcsin(d[1]/np.linalg.norm(d))); H=np.hypot(CZ[0]-E[0],CZ[2]-E[2]); el=np.arctan2(CZ[1]-E[1],H); yc=np.degrees(np.arctan2(CZ[0]-E[0],CZ[2]-E[2]))
    rng=np.random.default_rng(int(sys.argv[4]) if len(sys.argv)>4 else 0); K=set()
    while len(K)<N:
        row=rng.integers(44,47)+rng.uniform(-.03,.33); pit=np.degrees(el-np.arctan((24-row)/24*np.tan(np.radians(15)))); dy=rng.uniform(-1.2,1.2); K.add((int(round(-((yc+dy-y+180)%360-180)/TX)),int(round((pit-q)/TY))))
    K=sorted(K); r=O.prun([rot(p,*k) for k in K]); S=np.array([o['score'] for o in r]); W=[k for k,s in zip(K,S) if s>=4500]; print(run,nA,N,'4500s',len(W),W); pickle.dump(W,open('/tmp/w/lat2_%s_%d.p'%(run,nA),'wb'))
