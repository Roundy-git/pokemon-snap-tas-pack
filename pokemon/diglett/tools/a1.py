# C-left/C-up tap before block 2 to shift the Diglett clock by one tick; then ride to just before the C-up
from q2 import *
n=int(sys.argv[1]); e=Gm('a%d'%n,secs=116); e.load('/srv/bz/w/p0.State'); e.c={}; e.log=[]; TK=0x80040CF4
if n: [e.step('C_Left') for _ in range(4)]; [e.step() for _ in range(n)]; [e.step('C_Up') for _ in range(4)]
while not (e.mt() or 0)>=2: e.step()
T0=e.w(TK); print(n,'enter',T0,e.n,flush=True)
while e.w(TK)<T0+1459: e.step()
for _ in range(8): e.step('C_Left')
while e.w(TK)<T0+2030: e.step()
e.save('/srv/bz/w/A%d.State'%n); pickle.dump((list(e.log),T0),open('/srv/bz/A%d.pk'%n,'wb')); print(n,'saved',e.w(TK),round(e.mt(),5),e.rf(M+4)); e.close()
