import r1; from f2 import *
tag,S,Tp=sys.argv[1:4]; e=start('f3'+tag,S)
for tph,ex in [tuple(map(int,x.split(','))) for x in sys.argv[4:]]:
    r1.EX=ex; r,last=run(e,S,float(Tp),3957,.08,.39,tph,.177,.466); print(tph,ex,ages(r),'eye',[round(v,1) for v in struct.unpack('>3f',r[8:20])],flush=True)
e.close()
