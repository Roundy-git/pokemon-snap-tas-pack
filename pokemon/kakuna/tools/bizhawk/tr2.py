from ride import *
w=int(sys.argv[1]); e=Biz('t%d'%w,secs=200); e.step(); t0=time.time(); OUT=[]; Y0=[1091.13,778.121,908.516,994.859,969.702,936.646]
for ro,rel,mz,cd in json.loads(sys.argv[2]):
    e.load('/srv/bz/w/n900_1998.State'); n0=e.n; sk=Stick(2.5,60); L=[]; z=False
    for i in range(900):
        s=st(e); m=s['k']+s['p']; s['m']=m; L.append(s); ls=s['ls']; T=ls-2244
        if T>=0 and (T>150 or T<3): s['P']=poks(e,(14,101,125))
        if T>=200: break
        b='R' if (ls>=1817 and ls<rel) else ''; z=z or m>=mz
        if z: b+=' Z'; wx=-h(wrap(1.704-s['yaw']),420,.0012); wy=h(.322-s['pit'],420,.0012)
        else:
            wy=0
            if m<1.32: wx=0
            elif s['c']<cd and m<1.47: wx=-h(wrap(tang(m)-ro-s['yaw']),70,.02)
            else: wx=-h(wrap(tang(m)-s['yaw']),70,.02)
        x,y=sk.go(wx,wy); x=0 if abs(x)<7 else x; y=0 if abs(y)<7 else y; e.step(b.strip(),x,y)
    q=[s for s in L if s['ls']==2244 or s['ls']==2422 or s['ls']==2423]
    P=[p for p in next(s for s in L if s['ls']>=2244)['P'] if p[0]==14]
    OUT.append(((ro,rel,mz,cd),L,e.log[n0:])); print((ro,rel,mz,cd),[round(Y0[i]-P[i][1][1]) for i in range(6)],[(s['ls'],round(s['m'],4),round(s['c'],3),[round(v,1) for v in s['eye']],round(s['yaw'],4),round(s['pit'],4),s['df']) for s in q],flush=True)
pickle.dump(OUT,open('tr2_%d.p'%w,'wb')); e.close()
