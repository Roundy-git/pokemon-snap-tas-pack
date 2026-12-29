from ph import *
V,R,H=pickle.load(open('land_z1.p','rb')); i=3; print(V[i]); inp=H[i]; want=R[i]
e=Biz('fin6',secs=110); menu(e)
while e.n<286: e.step()
for n in range(6): e.step('A' if n<2 else '')
for b,x,y in inp: e.step(b,x,y)
b=bytes(e.rd(0x800B0598,0x3a0)); print('photo identical',b==want,len(inp),prun([b],n=1)[0]['score'])
e.save('/srv/bz/w/FN3.State'); os.system('chmod a+r /srv/bz/w/FN3.State'); pickle.dump((list(e.log),b),open('fin6.p','wb')); e.close()
