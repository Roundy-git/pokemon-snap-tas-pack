from lib import *
v=float(sys.argv[1]); st=sys.argv[2]; stop=float(sys.argv[3]); e=Biz('l%s%s'%(v,st),secs=100); t0=time.time(); e.step(); e.load('/srv/bz/w/%s.State'%st); L=[]
while time.time()-t0<85:
    e.ev('memory.writefloat(%d,%r,true)'%((M+4)&0x7fffff,v)); e.step(); c=cart(e); L.append((c[0]+c[1],c[2],ang(e)[2],T(e)))
    if c[0]+c[1]>stop: break
pickle.dump(L,open('lat_%s_%s.p'%(st,v),'wb')); print(v,len(L),L[0],L[len(L)//2],L[-1],time.time()-t0); e.close()
