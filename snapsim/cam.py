from rd import *
def camera(e,a,f):
    e=np.asarray(e,np.float32);a=np.asarray(a,np.float32);P=np.zeros(16,np.int32); L.camera(p(e),p(a),C.c_float(f),p(P)); return P.reshape(4,4)
if __name__=='__main__':
    for i in range(5):
        b=open(f'/srv/bz/w/gr1/{i}.ram','rb').read(); r=np.frombuffer(open('/srv/bz/w/gr1/ph','rb').read()[0x3a0*i:],'>f4',8); s=extract(b); print(i,(camera(r[2:5],r[5:8],30)-s['P']).ravel().tolist())
