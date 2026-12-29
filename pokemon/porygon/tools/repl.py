import sys,os,io,traceback,contextlib,time
sys.path.insert(0,'/tmp/w')
from lib import *; import pg
from gmap import ground
tag=sys.argv[1]; D='/tmp/w/rq_'+tag; os.makedirs(D,exist_ok=True)
for f in os.listdir(D): os.remove(D+'/'+f)
e=Biz('rp'+tag); e.step(); S='/srv/bz/w/'
G=globals(); n=0; last=time.time()
exec(open('/tmp/w/drv.py').read(),G)
open(D+'/ready','w').write('1')
while time.time()-last<2400:
    f='%s/%d.py'%(D,n)
    if not os.path.exists(f): time.sleep(.05); continue
    time.sleep(.02); src=open(f).read(); out=open('%s/%d.out'%(D,n),'w',buffering=1)
    with contextlib.redirect_stdout(out):
        try: exec(src,G)
        except BaseException: traceback.print_exc(file=out)
    out.close(); os.rename('%s/%d.out'%(D,n),'%s/%d.done'%(D,n)); n+=1; last=time.time()
e.close()
