# where the game first leaves the simulator: dv.py state zfile
from take import *
st_,f=sys.argv[1:3]; d=pickle.load(open(f,'rb')); w=ldw('w_%s.p'%st_); L,zs=lst(w,d['acts'],d['S']); g=G('dv'); g.load(st_); z=cpw(w); i=0; k=0; last=[0,0,0]; PH=[[],[],[]]
while i<len(L):
    n=g.step(bn(L[i][0]),L[i][1],L[i][2])
    for _ in range(n): wstep(z,*L[i])
    i+=n; of=OFFW[g.z.blk]; R=[]
    if i<1: continue
    for j,(m,v) in enumerate(zip(g.mons(),z.v)):
        e=min(math.hypot(m['x']-a-of[0],m['z']-b-of[1]) for a,b in PH[j]+[(v.x,v.z)]); PH[j]=[(v.x,v.z)]; R.append(e)
        if abs(e-last[j])>1.5 and n==1 and k<26: k+=1; print('step',i,'V%d'%(j+1),'off',round(e,1),'from',round(last[j],1),ANN[m['an']],round(m['at'],1),'sim',SN[v.st],v.an,round(v.at,1),'game items',[(hex(t['id']),t['st'],round(t['rest'],1)) for t in g.items()],'q %.3f'%q(z),'err',round(g.last,3),flush=True)
        if n==1: last[j]=e
g.e.close()
