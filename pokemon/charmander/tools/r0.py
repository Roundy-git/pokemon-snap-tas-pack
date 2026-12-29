import sys; sys.path[:0]=['/tmp/r']; from rl import *
# ride volcano with no input / held left / held right from block 3 on; log cart, save states
e=Biz('r0',secs=400); e.step(); menu(e); L=[]; last=-1; t0=time.time(); pr=-1
while time.time()-t0<230:
    e.step('A' if e.n<330 and e.n>200 and e.n%2==0 and e.w(0x80366BAC)==0 else '')
    if not e.w(0x80366BAC): continue
    c=cart(e); L.append((e.n,c))
    if c['blk']!=last:
        last=c['blk']; e.save('/srv/bz/w/b%d.State'%last); print(e.n,time.time()-t0,c,[ (p['id'],p['beh']) for p in pokes(e,None)],flush=True)
        pickle.dump((L,e.log),open('/tmp/r/r0.p','wb'))
    if last>=5 and c['p']>.5: break
    if last==4 and c['p']>.3 and pr<0: pr=1; open('/tmp/r/ram4.bin','wb').write(e.rd(0x80000000,0x800000))
pickle.dump((L,e.log),open('/tmp/r/r0.p','wb')); e.close()
