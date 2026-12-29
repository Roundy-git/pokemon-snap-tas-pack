import r1; from fin import *
# continuous run: menu + b78d6 + ride(r=3,n=32,K=7) + the log of fa_g (hold, face front, apple, zoom, one push, photo)
s,x=pickle.load(open('fa_g.p','rb'))[0]
e=R('full5120',secs=900); e.watch=False; e.sp={}
menu(e,4)
while e.n<510: e.step()
for q in pickle.load(open('b78d6.log','rb')): e.step(*q)
print('b78d6',sig(e),e.n,flush=True); e.tg='full5120'; ride(e,3,32,7)
for q in x[4]: e.step(*q)
r=photo_rec(e); print('same record as test',r==x[0],'aim',ang(struct.unpack('>6f',r[8:32])),'n',e.n,len(e.log)); e.save('/srv/bz/w/SHOT5120.State'); e.shot('/srv/bz/w/SHOT5120.png'); pickle.dump((e.log,r),open('full_5120.p','wb')); e.close()
from oracle import prun
o=prun([r],n=1)[0]; print('SCORE',o['score'],o['same'],o['clr'][:3])
