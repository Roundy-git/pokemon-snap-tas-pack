import sys; from fin import *; from rl import *
l=int(sys.argv[1]); L,X=full(); e=Biz('chk%d'%l,secs=300); [e.step() for _ in range(l)]
for i,a in enumerate(L): e.step(*a)
for _ in range(4): e.step('Z')
ph=[e.rd(0x800B0598+j*0x3a0,0x3a0) for j in range(16)]; print('lead',l,len(L),'photo same',X['photo'] in ph,[j for j in range(16) if ph[j]==X['photo']],flush=True); e.save('/srv/bz/w/full%d.State'%l); e.close()
