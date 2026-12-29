from two import *
tr=[]; 
for s,_ in pickle.load(open('/srv/bz/s/r1N.p','rb')):
    if s['W']: tr.append((s['k']+s['p'],s['E'][0]+s['W'][0],s['E'][2]+s['W'][2],s['T']))
tr=[t for t in tr if t[0]<1.665]+[(m,*eye(m,.5)[[0,2]],0) for m in np.arange(1.67,2.76,.02)]
for t in tr[::12]: print([round(v,2) for v in t], 'S1 spawn',round(math.hypot(t[1]-4138,t[2]+4154)),'hill A',round(math.hypot(t[1]-6270,t[2]+5880)),'hill B',round(math.hypot(t[1]-6198,t[2]+5558)))
from gm import ground
for p in ((6198,-5558),(6270,-5881),(6150,-6001),(6232,-5750),(5860,-4448),(5200,-4500),(4600,-4700),(6000,-5000)): print(p,ground(*p)[0],inR(RA,*p),'closest track',min((round(math.hypot(t[1]-p[0],t[2]-p[1])),round(t[0],2)) for t in tr))
