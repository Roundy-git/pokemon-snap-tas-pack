from ch import *
L=pickle.load(open('/srv/bz/s/ca_t3.log','rb'))[0]; b=Bot('dd','ca_t3.State',L,secs=112)
b.press('C_Right'); b.wait(18); s=b.st(); b.save('dd0')
for i in range(150):
    b.step('',0,60)
    if i%30==29: s=b.st(); print(s['T'],'m',round(s['m'],3),'pit',round(s['pit'],3),'cur',[round(v,3) for v in cur(b.e,s['E'])])
b.wait(12); s=b.st(); print('max',cur(b.e,s['E'])); 
for yaw_ in (0,):
    b.press('A'); la=None
    for i in range(70):
        for _ in range(4): b.step()
        s=b.st(); a=[[round(v+s['W'][j]) for j,v in enumerate(i_[1])] for i_ in items(b.e)]; a=[q for q in a if q[2]>-4000]
        if a!=la: print(s['T'],a,'cart',[round(v) for v in s['G']]); la=a
b.e.close()
