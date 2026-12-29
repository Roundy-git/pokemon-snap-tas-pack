import sys; sys.argv=['r','f','n4700.st','d.log','4700','7000','200','5600','6200','6400','6600','6800','7000']
from ride import *
import ride
e=BB('f'); menu(e); e.load('/srv/bz/w/n4700.st'); e.log=pickle.load(open('/srv/bz/w/d.log','rb'))[:4700]; e.n=4700
ride.ride(e,lambda e:('A',0,0) if 4770<=e.n<4776 else ('',0,0)); pickle.dump(e.log,open('/srv/bz/w/f.log','wb')); e.close()
