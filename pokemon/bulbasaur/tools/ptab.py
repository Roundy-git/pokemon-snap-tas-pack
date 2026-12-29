from crc import *
C.setcfg(100,100,0x3ff,0x3ff,0,176)
def one(a):
    t,k=a; q=1.3; x,z=rail(q,0); X,Z=1800.,-4070.; D=math.hypot(X-x,Z-z); b=math.atan2(X-x,Z-z); h=gnd(X,Z)[1]
    rel=k*2*math.pi/16; yaw=(b+math.pi+rel)%6.2832   # rel 0 = facing the camera
    v=[q,0,100,b,math.atan2(h+50-100,D),X,Z,yaw,9,t,800,-2400,0,9,0,700,-2100,0,9,0,0,0]; s,o=sc(v); return o[0][2],o[0][0],o[0][1],D
if __name__=='__main__':
    import multiprocessing as mp
    J=[(t,k) for t in range(0,176,4) for k in range(16)]
    with mp.Pool(4) as p: r=p.map(one,J,16)
    print(set(round(a[3]) for a in r)); A=np.array([a[2] and a[0]*a[1]/a[2]*(a[3]/455)**2 if 1 else 0 for a in r]).reshape(44,16)
    np.set_printoptions(linewidth=200); print(A[::3].round().astype(int)); pickle.dump(A,open('ptab.p','wb'))
    open('s/ptab.h','w').write('static const float PTB[44][16]={%s};\n'%','.join('{'+','.join('%.0f'%x for x in q)+'}' for q in A))
