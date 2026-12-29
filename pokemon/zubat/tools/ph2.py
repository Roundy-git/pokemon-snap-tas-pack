from ph1 import *
# track one zubat from start, report what is seen: argv beh
B=int(sys.argv[1]); e=Biz('ph2%d'%B,secs=200); e.step(); e.load('/srv/bz/w/start.State'); e.step(); A=Aim(); fl=0; pv=None; n=0; last=-99; S=[]
for i in range(480):
    T=e.w(0x80040CF4); P={z['beh']:z for z in pokes(e)}; c=cam(e); q=P.get(B)
    if not q: break
    v=[(q[a]-b)/(T-pv[0]) for a,b in zip('xyz',pv[1])] if pv and pv[0]!=T else [0]*3; pv=(T,[q[a] for a in 'xyz'])
    x,y,ey,ep=A(c,(q['x'],q['y'],q['z']),v); h=math.hypot(ey,ep)
    if h<.012 and i-last>14: last=i
    e.step('Z A' if i-last<2 else 'Z',x,y); f=e.w(0x8033E138)
    if f!=fl: print('beh',B,'FLAG',hex(f),'T',T,'i',i,flush=True); fl=f
    if i%30==0: e.shot('/srv/bz/w/q%d_%d.png'%(B,i)); S.append((i,T,round(ang(c)[0],3),round(ang(c)[1],3),round(h,3)))
print(S); e.close()
