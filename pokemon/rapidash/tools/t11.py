from drv import *
tag,kc,yw,pt,rr=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),sys.argv[5]; d=D('t11'+tag,'S0',secs=100); r='R' if rr=='R' else ''
while d.k<kc:
    if d.k<10: d.step('',0,min(50,10*d.k+10))
    elif d.k<12: d.step('A',0,0)
    else: d.step(r)
for i in range(3): d.step(('C_Left '+r).strip())
while d.k<kc+16: d.step(r)
while d.k<57 or (abs(d.aim[0]-yw)>.04 or abs(d.aim[1]-pt)>.04) and d.k<75: d.steer(yw,pt,r,mx=72,gain=400)
T=d.pred(); print(d.info(),[(int(a),p.astype(int).tolist()) for a,p in d.contacts(simthrow(d.E+.5*d.vel(),d.vel(),1,400))])
d.sx=d.sy=0
for i in range(2): d.step(('A '+r).strip())
d.save('M'+tag)
while d.k<150: d.step(r)
while d.k<400:
    d.step('')
    if d.k%25==0:
        q=[q for q in d.P if q['o']&0xfffff==0x270]
        q and print(d.k,hex(q[0]['anim'])[-4:],round(q[0]['x']),round(q[0]['y']),round(q[0]['z']),end=' | ')
print([(round(i['p'][0]),round(i['p'][1]),round(i['p'][2])) for i in d.I]); print([v for v in d.ev if v[1]==0x270]); d.e.close()
