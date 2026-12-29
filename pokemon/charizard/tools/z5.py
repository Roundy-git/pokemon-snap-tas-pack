from emu import *; from c2 import *; import shutil,time
e=Emu('/mnt/project-files/Pokemon Snap (USA).z64','a'); log=[]; t0=time.time()
def cb(e):
    if e.f==2: e.load('q109.st')
    if e.f<8: return
    s=snap(e); log.append((e.f,s['eye'],s['at'],s['blk'],[(p['id'],p['P'],p['Y'],p['t']) for p in s['p'] if p['id'] in(5,6,1027,1031)]))
    if e.f%300==0: e.shot(f'/tmp/w/r{e.f:05d}.png')
    if time.time()-t0>80 or e.f>4200: e.stop()
e.run(cb); pickle.dump(log,open('/tmp/w/rail.p','wb'))
for l in log[::60]: print(l[0],[round(x) for x in l[1]],l[3],[(i,[round(x) for x in P]) for i,P,Y,t in l[4]])
