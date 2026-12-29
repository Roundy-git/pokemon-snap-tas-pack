from photo import *
import struct
# follow the jumper in the game step by step: yaw, place, state and the direction to its apple
n=sys.argv[1]; x=pickle.load(open(n+'.p','rb')); P=L('jy'+n,'/srv/bz/w/%s.State'%n,60); P.lt=0; q=np.frombuffer(x[4],cr.SM).copy(); q[0]['ty']=.12; q[0]['dl']=8; O=[]
while P.T()<6372:
    P.aimat(.1,-.345,P.T()+1) if P.T()<6340 else P.step('Z')
    if not P.done: continue
    c=capS(P); T=int(c[0]['T']); cr.run(q,T-int(q[0]['T'])); 
    for k in range(6):
        a,b=c[0]['c'][k],q[0]['c'][k]
        if a['st']==2:
            ap=[(math.atan2(z['p'][0]-a['x'],z['p'][2]-a['z']),math.hypot(z['p'][0]-a['x'],z['p'][2]-a['z'])) for z in c[0]['a'][:c[0]['na']] if z['on']]; near_=min(ap,key=lambda t:t[1]) if ap else (0,0)
            O.append((T,k,round(float(a['yaw']),3),round(float(b['yaw']),3),int(b['st']),round(float(a['at']),1),round(near_[0],3),round(near_[1]),round(float(a['x']-b['x']),1),round(float(a['z']-b['z']),1)))
P.e.close()
for o in O: print('T%d mon%d yaw game %.4f sim %.4f simst %d at %.0f | to apple %.3f dist %d | dx %.1f dz %.1f'%o)
