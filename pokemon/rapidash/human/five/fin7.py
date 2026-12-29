from ph import *
R=pickle.load(open('rsw_b.p','rb')); r=max(R,key=lambda r:r[0]); inp=r[7]; want=r[6]; print(r[:3],r[3:6],len(inp))
e=Biz('fin7',secs=112); menu(e)
while e.n<286: e.step()
for n in range(6): e.step('A' if n<2 else '')
for b,x,y in inp: e.step(b,x,y)
b=bytes(e.rd(0x800B0598,0x3a0)); print('photo identical',b==want,len(inp),prun([b],n=1)[0]['score'])
e.save('/srv/bz/w/FN5.State'); os.system('chmod a+r /srv/bz/w/FN5.State'); pickle.dump((list(e.log),b),open('fin7.p','wb')); e.close()
