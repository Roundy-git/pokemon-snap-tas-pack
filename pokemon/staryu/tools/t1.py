from bot import *
e=Biz('t1',secs=200); e.step(); e.load('/srv/bz/w/R_b3.State'); e.step(); t0=time.time(); n=0; shot=0; L=[]; ph=0
while time.time()-t0<70:
    c=st(e); q=star(e,3); 
    if not q: print('gone',c['T']); break
    if q['st']==0 and False: pass
    y,p,d=ang(c,mid(q)); o=e.rf(0x802D2828)
    dy=wr(y-c['yaw']); btn='Z'; x=yy=0
    T=c['T']
    L.append((c,q,o))
    if ph==0:
        # zoom and track
        x,yy=stick(c,y,p); n+=1
        if n>30 and abs(dy)<.015 and abs(p-c['pit'])<.015 and d<2600: btn='Z A'; ph=1; print('photo',T,d,c['p'],flush=True)
    else:
        x,yy=stick(c,y,p); ph+=1
    if n%40==0 or ph in(3,10): print(T,c['blk'],round(c['p'],3),'d%.0f'%d,'dy%.2f'%dy,'pit %.2f/%.2f'%(p,c['pit']),hex(q['st']),hex(e.w(q['u']+0x94)),round(o,2),flush=True)
    if ph in (60,150) : e.shot('/srv/bz/w/t1_%d.png'%ph)
    e.step(btn,x,yy)
    if ph>900: break
    if c['blk']==4 and c['p']>.9: break
pickle.dump((L,e.log),open('t1.p','wb')); e.close()
