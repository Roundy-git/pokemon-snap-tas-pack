# r1.py : play a conversion plan and log simulator vs game after every 10 steps
from feed import *
n,k,tag=sys.argv[1],int(sys.argv[2]),sys.argv[3]; R=pickle.load(open('a1_%s.p'%n,'rb')); r=R[k]
w=wb(open('st/w_%s.wb'%n,'rb').read()); w.nrand=0; L,z=steps(w,r[1],0,r[3]); L+=[(0,0,0)]*70
g=G('r1'+tag,55); g.load(n); i=0; ZE,i,note=feed(g,w,L,tag,40); print('steps',i,len(L),note[-8:]); 
print(P(ZE[i]),dsc(ZE[i]),'\n',gsc(g)); g.save(tag); open('st/w_%s.wb'%tag,'wb').write(bytes(world(g))); g.e.close()
