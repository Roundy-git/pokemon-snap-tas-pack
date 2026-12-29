from base import *
E=rd('/srv/bz/w/e.csv.in'); q=BASE+[('',0,0)]*(2690-2632)+E; q=q[:5130]+[('',0,0)]*80
tr.make_bk2('/srv/bz/w/fin.bk2',q); print(len(q))
