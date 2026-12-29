from G import *
g=P(sys.argv[1]); e=g.e; r=float(sys.argv[2]); hi=float(sys.argv[3]); y=float(sys.argv[4])
g.load('r60'); trk(g,T_hit((600,y,-2747),r=r,hi=hi),'B'); 
b=None
for i in range(80):
    g.step(); it=[i['p'] for i in items(e) if i['id']==162]
    if it: b=min(b or (9e9,),(math.dist(it[-1],(600,149,-2747)),it[-1]))
m=g.mons()[0]; print(sys.argv[1:],b,AN.get(m['anim']),m['at'],m['x'],m['z'],flush=True)
if AN.get(m['anim'])!='idle':
    ride(g,150); m=g.mons()[0]; print('   ',AN.get(m['anim']),m['at'],m['x'],m['z'])
e.close()
