from thr import *
c=Ctl('t1','/srv/bz/w/n200.State',{}); t=time.time()
while c.T()<310: c.step()
c.st={}; c.look()
for i in range(3): c.step('C_Left')
while c.T()<327: c.step()
S=c.save('t0'); tg=lambda T:(2457,1090,-585)
b=throw(c,S,38,tg,(20,-58),tol=45); print('1:',b,c.T(),view(c.e),'%.0fs'%(time.time()-t),flush=True)
pickle.dump(c.save('thr1'),open('t1.p','wb'))
while c.T()<int(b[2])+20:
    c.step()
    if c.T()%12==0 or c.T()>int(b[2])-6: print(c.T(),hex(c.P[1]['anim']),[round(c.P[1][k]) for k in 'xyz'],[(i[1].hex(),[round(x) for x in i[2]],[round(x,1) for x in i[3]]) for i in items(c.e)])
c.e.close()
