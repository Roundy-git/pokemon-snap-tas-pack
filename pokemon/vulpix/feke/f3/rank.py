import sys; sys.argv=['x','1','1','L','1']; exec(open('/srv/v/wrfit.py').read().split("if __name__=='__main__':\n    end")[0]); import glob
from lib import record
R=[]
for f in glob.glob('/srv/v/top_*.p'):
    for t,v,c in pickle.load(open(f,'rb')): R.append((t,v,c,f.split('/')[-1]))
R.sort(key=lambda q:-q[0]); R=R[:12]; pickle.dump(R,open('/srv/v/rank.p','wb')); B=[]
for t,v,c,f in R:
    ms=[dict(id=37,anim=c['a'][i][0],time=c['a'][i][1],pos=(c['p'][i][0],gh(*c['p'][i]),c['p'][i][1]),yaw=c['y'][i],pose=POSE.get(c['a'][i][0],0)) for i in range(3)]
    B.append(record(2,3,c['eye'],at_of(c['eye'],*c['v']),ms)); print(t,f,c['a'],'pitch',round(math.degrees(c['v'][1]),1),'eye',[round(float(x)) for x in c['eye']],'h',[round(gh(*p)) for p in c['p']])
open('/srv/v/rank.bin','wb').write(b''.join(B))
b=pickle.load(open('/srv/v/ph_L4_5730.p','rb'))['b']; print([(q['anim'],q['pose']) for q in mons_of(b)] if 'mons_of' in globals() else '')
