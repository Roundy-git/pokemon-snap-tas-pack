from ch import *
# c2.py tag state btn  x,z,gap ...   throws for the second Slowpoke, prints its distance to the shoreline
SH=lambda z:5497.53+(-2018.5-z)*.0329
tag,src,btn=sys.argv[1:4]; TG=[tuple(map(float,a.split(','))) for a in sys.argv[4:]]
L=pickle.load(open('/srv/bz/s/%s.log'%src,'rb'))[0]; b=Bot(tag,src+'.State',L,secs=112); t0=time.time()
if btn!='-':
    for x in btn.split('+'): b.press(x); b.wait(18)
s=b.st(); print('start',s['T'],round(s['m'],3),'yaw',round(s['yaw'],2),[round(v) for v in s['G']])
lk=None; i=0; nxt=0; last=(5632,-2261); la=None
while time.time()-t0<92:
    if i<len(TG) and b.st()['T']>=nxt:
        ok,s,w=b.aim((TG[i][0],0,TG[i][1])); print('throw',i,ok,s['T'],round(s['m'],3),'lat',round(s['lat'],2),'d',round(w[2]),'pitch',w[1] and round(w[1],3)); b.press('A'); b.save('%s_t%d'%(tag,i)); nxt=b.st()['T']+TG[i][2]; i+=1
    for _ in range(4): b.step()
    s=b.st(); p=b.slow(s,last)
    if p:
        last=(p['x'],p['z']); a=b.apples(s)
        if p['k']!=lk or a!=la and s['T']%20<4 or s['T']%80<4: lk=p['k']; la=a; print(' ',s['T'],'m',round(s['m'],3),'S2',hex(p['k'])[-5:],round(p['x'],2),round(p['z'],1),'off shore',round(p['x']-SH(p['z']),2),'rim',round(math.hypot(p['x']-E2[0],p['z']-E2[2])-474.3),'apples',a,flush=True)
        if p['k'] in(0x8018df00,): break
    if s['m']>2.7: break
b.save(tag+'_end'); b.e.close()
