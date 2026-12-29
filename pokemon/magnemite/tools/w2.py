from k3 import *
import time
w,W3=int(sys.argv[1]),int(sys.argv[2]); jobs=eval(sys.argv[3]); mg.terrain(False); c=Run('w2%d'%w,jobs[w][0]); e=c.e; T0=time.time()
for base,wy,T,yp,pp,k in jobs[w::W3]:
    if time.time()-T0>float(sys.argv[4]): print('time'); break
    e.load(S+base+'.State'); c.log=pickle.load(open(W+base+'.log','rb')); c.x,c.y=c.log[-1][1:]; n0=len(c.log); par=n0-4606-515; tag='%s_%s_%d'%(base,wy,T); M=[]; D={}; it=[q['pos'] for q in items(e)][-1]
    for n in range(1,k+8):
        c.trk(wy if n<=T else yp,pp,mx=60,dead=.012); s=st(e); r=raw(e); d=[math.dist((s['eye'][0],0,s['eye'][2]),getpos(e,r[i])) for i in(1,3)]; M.append((n,round(d[0],1),round(d[1],1)))
        if n==k-35 or n==k-22: pickle.dump(scene(e,0,(it[0],it[2])),open(W+tag+'_%d.sc'%n,'wb')); c.keep(tag+'_%d'%n)
        if n>=k-3: D[n]=(s['eye'],[row(e,r[i]) for i in(1,2,3)])
    res=[]
    for n in D:
        eye,R=D[n]
        if R[0][2]!='run': res.append((n,'FLED')); break
        MM=[('hit',.7,*R[0][0],R[0][1]),('hit',.7,*R[1][0],R[1][1]),('pulse',R[2][3],*R[2][0],R[2][1])]; b=best(eye,MM); res.append((n,b[0],round(float(b[1]),2),round(float(b[2]),2)))
    print(tag,'par',(par)%2,'min lead',min((m[1],m[0]) for m in M),'M3',min((m[2],m[0]) for m in M if m[0]<k-20),'c',round(s['c'],3),res,flush=True)
e.close()
