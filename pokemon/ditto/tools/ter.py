import sys; sys.path[:0]=['/srv/sim','/srv/sim/s']
import an
from lib import terrains
L=list({(4,1,(int(round(e[0]/100)*100),int(round((e[1]+b)/100)*100),int(round(e[2]/100)*100))) for e in an.E for b in(-1,20,40,60,79)}); print(len(L)); terrains(L)
