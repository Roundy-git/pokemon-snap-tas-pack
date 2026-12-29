import pickle,struct,math,glob
for f in sorted(glob.glob('/tmp/sy/s3?.p')):
    for r in pickle.load(open(f,'rb')):
        (Tb,ox,oy,dt),L=r[0],r[1]; p=r[-1]; v=struct.unpack('>6f',p[8:32]); d=[v[i+3]-v[i] for i in range(3)]
        print(f[-4],r[0],'photo yaw %.3f pitch %.3f'%(math.atan2(d[0],d[2]),math.asin(d[1]/20)),'eye',[round(q,1) for q in v[:3]])
