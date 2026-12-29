from ride import *
tag,ph,out=sys.argv[1:4]; d=pickle.load(open(ph,'rb')); g=G('S',200,normal=True); g.load(tag+'_y'); n0=len(g.inp); T=d['inp'][n0:]; e=g.e
for i,u in enumerate(T):
    e.step(*u)
    if 'A' in u[0]: k=i
    if i>=3 and i<14: e.shot('/tmp/%s_%02d.png'%(out,i))
print(k,len(T)); e.close()
