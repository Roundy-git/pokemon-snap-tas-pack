from g import *
e=Biz('t0',secs=100); e.step(); menu(e); t=time.time(); seen=0
while e.n<700 and time.time()-t<55:
    e.step()
    if e.n%20==0:
        c=cart(e)
        if c['blk']!=-1: print(e.n,c['T'],c['blk'],round(c['m'],4),c.get('eye'),flush=True)
        if c['blk']==0 and c['m']>0:
            seen+=1
            if seen==2: e.save(st('start')); pickle.dump(list(e.log),open('st/root.p','wb')); break
print(e.n); e.close()
