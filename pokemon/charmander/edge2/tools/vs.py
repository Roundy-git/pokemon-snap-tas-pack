from photo import *
import glob
from pen import pen
for f in sys.argv[1:]:
    for c in pickle.load(open(f,'rb'))[:40:4]:
        s=np.frombuffer(c[2],cr.SM).copy(); b=c[6]; q=s.copy(); AN.doaim(vp(q),ct.c_double(b[1][1])); r=np.frombuffer(b[4],cr.SM).copy(); k=int(r[0]['T'])-int(q[0]['T']); AN.run(vp(q),k)
        d=[(round(float(r[0]['c'][i]['x']-q[0]['c'][i]['x']),1),round(float(r[0]['c'][i]['z']-q[0]['c'][i]['z']),1),round(wr(float(r[0]['c'][i]['yaw']-q[0]['c'][i]['yaw'])),2)) for i in range(5)]
        E=None; B=0
        AN.run(vp(q),max(0,b[0]-9-int(q[0]['T'])))
        for j in range(19):
            E=eyeS(q); M=mons(q[0]); v,o=pano(E,M); v-=pen(E,M,q[0]['a'][:q[0]['na']]) if v else 0; B=max(B,v); AN.run(vp(q),1)
        print(f[3:9],'real landing',round(c[0]),'simulated from the throw',round(B),d,'st',r[0]['c']['st'],'T',b[0],np.round(c[1],2))
