from s2bot import *
# first slowpoke chain, earlier start. args tag src lognote  x,z,Tmin ...
tag,src=sys.argv[1:3]; TG=[tuple(map(float,a.split(','))) for a in sys.argv[3:]]
b=SB(tag,src+'.State',secs=112); s=b.st(); print(s['m'],s['T'],[round(v) for v in s['G']],s['yaw']); b.press('C_Left'); b.wait(16); t0=time.time(); i=0; lk=None; last=(4138,-4154)
while time.time()-t0<72 and i<=len(TG):
    s=b.st()
    if i<len(TG) and s['T']>=TG[i][2]-60:
        for _ in range(3):
            ok=b.fine((TG[i][0],0,TG[i][1]),tol=.008,nmax=150,minT=TG[i][2])
            if ok: break
        s=b.st(); w=solve(b.e,s,(TG[i][0],0,TG[i][1]))
        print('throw',i,ok,s['T'],round(s['m'],3),'lat',round(s['lat'],2),'d',round(w[2]),w[1]); b.press('A'); b.save('%s_t%d'%(tag,i)); i+=1; continue
    for _ in range(4): b.step()
    s=b.st(); p=b.slow(s,last); last=(p['x'],p['z'])
    if p['k']!=lk or s['T']%100<4: lk=p['k']; print(' ',s['T'],'m',round(s['m'],3),'S1',hex(lk)[-5:],round(p['x']),round(p['z']),b.apples(s),flush=True)
    if i==len(TG) and s['T']>TG[-1][2]+560: break
b.e.close()
