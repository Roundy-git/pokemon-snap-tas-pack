from thr import *
w=int(sys.argv[1]); r=Thr('q%d'%w,80)
for x,y in [[(-50,0),(-30,0)],[(-20,0),(-40,0)],[(-60,40),(-30,60)],[(50,0),(-70,0)]][w]:
    r.load('/srv/bz/w/U0.State'); o=[]
    for i in range(46):
        r.step('',x if i<34 else 0,y if i<34 else 0); o.append('%.3f'%r.view()[0])
    print(x,y,'yaw',' '.join(o),'pit %.3f'%r.view()[1],flush=True)
r.e.close()
