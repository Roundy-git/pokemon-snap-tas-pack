import sys; sys.path[:0]=['/srv/ga','/srv/arc']
from feed import *
for n,rx,dax in (('q3180',-57,0),('q3262',-46,0),('q3804',20,.0224)):
    p='/srv/ga/st/%s.p'%n; i,z,u=pickle.load(open(p,'rb')); q=St(); C.memmove(C.byref(q),z,C.sizeof(q)); q.rx=rx; q.ax+=dax; pickle.dump((i,bytes(q),u),open(p,'wb'))
    p='/srv/ga/st/w_%s.wb'%n; w=wb(open(p,'rb').read()); w.c.rx=rx; w.c.ax+=dax; open(p,'wb').write(bytes(w))
