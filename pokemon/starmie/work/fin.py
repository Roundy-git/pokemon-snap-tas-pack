from real import *
sys.path.insert(0,'/srv/bz/score'); from score import prun
EY=np.load('EY.npy'); recs=[]; info=[]
for r in sorted(pickle.load(open('res_c.p','rb')),key=lambda r:-r[0])[:3]:
    eye=EY[r[1]]-OFF6; f=[float(np.arctan2(*(eye-(PT[k+1][r[2][k]]-OFF6))[[0,2]])) for k in range(3)]; y=[a+b for a,b in zip(f,r[4])]
    M=[dict(id=121,anim=r[3][k][0],time=r[3][k][1],pos=tuple(PT[k+1][r[2][k]]-OFF6),yaw=y[k]) for k in(2,1,0)]
    recs.append(record(5,6,eye,at_of(eye,*r[5]),M)); info.append((r[0],r[2]))
for r in sorted(pickle.load(open('draw.p','rb')),key=lambda r:-r[0])[:1]:
    eye=r[2]-OFF6; y0,rt,an=r[4]; M=[dict(id=121,anim=int(an[k]),time=float(round((r[1][k]*.8%80)/4)*4%80),pos=tuple(PT[k+1][r[1][k]]-OFF6),yaw=y0[k]+rt[k]*r[1][k]) for k in(2,1,0)]
    recs.append(record(5,6,eye,at_of(eye,*r[3]),M)); info.append((r[0],r[1]))
for a,b in zip(info,prun(recs)): print(a,b['score'],b['same'],b['clr'][:3],b['tot'][:3])
open('best.bin','wb').write(b''.join(recs))
