from g import *
e=Biz('nr',secs=3000); e.load('/srv/bz/w/v0.State'); e.log=[]; lb=None; t0=time.time(); i=0; L=[]
while i<40000:
    e.step(); i+=1
    if i%8==0:
        S=st(e)
        if S['eye'] is None: print('end',i); break
        if S['bi']!=lb: lb=S['bi']; e.save('/srv/bz/w/n%d.State'%lb); print('block',lb,i,S['T'],hex(e.w(0x80040F40)),round(time.time()-t0),flush=True); open('/srv/bz/w/n%d.i'%lb,'w').write(str(i))
        if i%800==0: print(i,S['T'],round(S['p'],3),round(S['lat'],2),round(time.time()-t0),flush=True); L.append((i,S)); pickle.dump(L,open('nr.p','wb'))
        if S['p']>6.02 and not os.path.exists('/srv/bz/w/n602.State'): e.save('/srv/bz/w/n602.State'); print('602',i)
        if S['p']>6.13: break
e.close()
