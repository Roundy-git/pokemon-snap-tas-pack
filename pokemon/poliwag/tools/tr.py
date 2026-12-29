from rl import *; import mv
I=mv.inputs('/srv/pw/pw.bk2'); e=Biz('tr',movie='/srv/bz/w/pw.bk2'); e.step(); e.load('/srv/bz/w/st_917.State')
L=[];ram={}
for f in range(917,2598):
    e.step(*I[f])
    if f%2==0 and e.w(0x80366BAC):
        L.append(dict(f=f,c=cart(e),p=pokes(e,None),seed=e.w(0x80040F40),lock=e.w(0x802E28AC),it=items(e)))
    if f in(960,2400,2594): ram[f]=e.rd(0x80000000,0x800000)
    if f in(960,1400,2023,2300): e.save('/srv/bz/w/pw_%d.State'%f)
pickle.dump((L,ram),open('tr.p','wb')); e.close()
