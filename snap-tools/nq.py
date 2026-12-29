import pickle,glob,sys
from box import ok,face
key=sys.argv[1]
for o in sys.argv[2:]:
    R=sum((pickle.load(open(f,'rb')) for f in glob.glob(f'/tmp/w/{o}_*.p')),[]); print(o,len(R),'hit',sum(r['hit'] is not None for r in R),'good',sum(all(ok(r)) for r in R))
    L=None
    for r in sorted(R,key=lambda r:r['q'][key]):
        q=r['q']; s=r['shots']; 
        t=('OK' if all(ok(r)) else '--',s and s[0][4][2],s and round(s[0][3]),s and round(s[0][2]),round(face(r),2),'' if r['hit'] else 'nohit','stop %s'%[(x[2],x[0]) for x in r['ev'] if x[1]=='idle'],'face %s'%[(x[2],x[0]) for x in r['ev'] if x[1]=='greet'][1:])
        if t!=L: print('  %.0f:'%q[key],*t)
        L=t
