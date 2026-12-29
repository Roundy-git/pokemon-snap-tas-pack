# fin2.py ph_file : join menu + ride + photo + Oak screens, write the BK2 (two versions, 0 and 1 frame later)
from b import *
import pickle; sys.path[:0]=['/mnt/project-files/bizhawk']; import mkbk2
M={'C_Up':'CU','C_Down':'CD','C_Left':'CL','C_Right':'CR'}
d=pickle.load(open(sys.argv[1],'rb')); e=Biz('fin2',secs=100); e.step(); menu(e)
while e.n<420:
    e.step()
    if e.n%6==0 and e.n>200 and cart(e)['m']>0.0: break
c=cart(e); root=list(e.log); e.load(st('start')); print(len(root),c,cart(e)); e.close()
def O():
    o=[]; mk=[]; st=lambda b='',x=0,y=0,n=1: o.extend([(b,x,y)]*n); sn=lambda s: mk.append((len(o),s))
    st(n=66); st('Start',n=2); st(n=50); sn('pause'); st(y=-80,n=2); st(n=12); st('A',n=2); st(n=70); sn('quit')
    for i in range(7): st('A',n=2); st(n=58)
    sn('oak1'); st('A',n=2); st(n=60); st('B',n=2); st(n=40); st('B',n=2); st(n=40); sn('album'); st(y=-80,n=2); st(n=14); st(y=-80,n=2); st(n=14); st('A',n=2); st(n=70); sn('go')
    for i in range(12): st('A',n=2); st(n=68); sn('o%d'%i)
    for i in range(12): st("A",n=2); st(n=68); sn("p%d"%i)
    st(n=150); sn('end'); return o,mk
o,mk=O(); base=len(root)+len(d['inp'])
for l in (0,1):
    Y=[('',0,0)]*l+root+list(d['inp'])+o
    mkbk2.write('/srv/bz/w/vul%d.bk2'%l,[mkbk2.line(' '.join(M.get(q,q) for q in x[0].split()),x[1],x[2]) for x in Y],author='Roundy')
pickle.dump(dict(base=base,mk=mk,n=base+len(o),b=d['b'],sc=d['sc']['score']),open('/srv/bz/w/vul.p','wb')); print(len(root),len(d['inp']),base,len(o))
