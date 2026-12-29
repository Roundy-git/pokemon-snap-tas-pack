from ride import *
w=int(sys.argv[1]); N=int(sys.argv[2]); e=Biz('t%d'%w,secs=200); e.step(); t0=time.time(); OUT=[]; Y0=[1091.13,778.121,908.516,994.859,969.702,936.646]
j=int(sys.argv[3]) if len(sys.argv)>3 else 0
while time.time()-t0<92:
    e.load('/srv/bz/w/n900_1998.State'); n0=e.n; sk=Stick(2.5,60); L=[]; g=(w+3*j)+2; 
    for i in range(700):
        s=st(e); m=s['k']+s['p']; s['m']=m; L.append(s); ls=s['ls']
        if ls>=2244: break
        b='R' if (ls>=1803+g and ls<1930) else ''
        if m<1.32: wx=0
        elif s['c']<.97 and m<1.47: wx=-h(wrap(tang(m)-1.0-s['yaw']),70,.02)
        else: wx=-h(wrap(tang(m)-s['yaw']),70,.02)
        x,y=sk.go(wx,0); x=0 if abs(x)<7 else x; e.step(b,x,0)
    P=[p for p in poks(e,(14,))]; S=[Y0[i]-P[i][1][1] for i in range(6)]
    f='/srv/bz/w/t_%d.State'%g; e.save(f); OUT.append((g,S,L,e.log[n0:],f)); print(g,ls,round(m,4),round(s['c'],3),round(s['yaw'],3),[round(x) for x in S],round(time.time()-t0),flush=True); j+=1
pickle.dump(OUT,open('tr1_%d_%d.p'%(w,OUT[0][0]),'wb')); e.close()
