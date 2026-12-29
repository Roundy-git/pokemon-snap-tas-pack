# rail lines from the game's path data for block 1,2 (exact lines, fix=1)
import sys,os,pickle,math; sys.path[:0]=['/tmp/sh/snap','/tmp/cl']; os.environ['SNAP_RAM']='/tmp/sh/ram2.bin'; os.chdir('/tmp/sh/snap')
from sprall import *
R=[]
qs=np.arange(1.6,3.0,.0025); L=[]
for q in qs:
    b=int(q); r=[]
    for j in (1,2):
        p=B[b]; g=W(W(p+4)); ma=W(g+0x18); qq=W(ma+4*j); D=W(qq+4); w0=[F(W(p+4)+4+4*i)*100 for i in range(3)]; K=pmap(qq); m=(q-b)*100; v=float(np.interp(m,[k[0] for k in K],[k[1] for k in K])); e=ev(D,v,1); r+=[e[0]+w0[0],e[2]+w0[2]]
    L.append(r)
L=np.array(L); pickle.dump((qs[0],.0025,L),open('/tmp/sh/s/rail.p','wb'))
R=pickle.load(open('/tmp/cl/rd_F.p','rb')); 
for f in range(200,640,60):
    c=R[f][1]; q=c['blk']+c['p']; i=(q-1.6)/.0025; a=L[int(i)]*(1-i%1)+L[int(i)+1]*(i%1); print(round(q,3),[round(x) for x in a],'mid',round((a[0]+a[2])/2),round((a[1]+a[3])/2),'real',round(c['eye'][0]),round(c['eye'][2]))
# flight check
import importlib.util as iu; _s=iu.spec_from_file_location('clp','/tmp/cl/path.py'); clp=iu.module_from_spec(_s); _s.loader.exec_module(clp); Path=clp.Path

PT=[Path(a) for a in(0x80141d98,0x80141e8c,0x80141f80,0x80142074)]; pickle.dump([np.array([p.at(k) for k in range(int(p.steps())+1)]) for p in PT],open('/tmp/sh/s/paths.p','wb'))
sp=[(4840,-3473),(4553,-3205),(4678,-3444),(4919,-2884)]
o={}
for f,c,P in R:
    for m in P:
        if m['id']==90 and not m['fl']&1: o.setdefault(m['o'],[]).append((c['T'],m['x'],m['y'],m['z'],m['yaw'],m['at']))
for k,v in o.items():
    i=min(range(4),key=lambda i:math.hypot(v[0][1]-sp[i][0],v[0][3]-sp[i][1])); e=[]
    for r in v[::25]:
        t=r[0]-v[0][0]; 
        if t<len(PT) and 0: pass
        if t<PT[i].steps(): a=PT[i].at(t); b=PT[i].at(t-1) if t else a; e.append((t,round(math.dist(a,r[1:4]),1),round(math.dist(b,r[1:4]),1),round(r[4]*90/math.pi,1)))
    print('S%d'%(i+1),e)
