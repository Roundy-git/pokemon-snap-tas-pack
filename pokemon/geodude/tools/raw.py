from ae import *
PH=pickle.load(open('/srv/bz/j/en.p','rb'))[1]
def cr(E,y,p): return setf(PH,8,*E,E[0]+20*math.cos(p)*math.sin(y),E[1]+20*math.sin(p),E[2]+20*math.cos(p)*math.cos(y))
def ok(p): return sorted(round(q[1],1) for q in p['g'])[:2]==[9.8,18.5]
U,W=.0003136,.0001875
