from ph import *
V,R,H=pickle.load(open('h12_l.p','rb')); i=0; inp=H[i]; want=R[i]
e=Biz('fin5',secs=170); menu(e)
while e.n<286: e.step()
off0=int(sys.argv[1]) if len(sys.argv)>1 else 0
for n in range(6): e.step('A' if n<2 else '')
print('T',e.w(0x80040CF4),off(e),e.n)
for b,x,y in inp: e.step(b,x,y)
b=bytes(e.rd(0x800B0598,0x3a0)); print('photo identical',b==want,len(inp)); 
if b!=want: print(sum(x!=y for x,y in zip(b,want)),cart(e))
e.save('/srv/bz/w/FN2.State'); os.system('chmod a+r /srv/bz/w/FN2.State'); pickle.dump((list(e.log),b),open('fin5.p','wb')); e.close(); print(prun([b],n=1)[0]['score'])
