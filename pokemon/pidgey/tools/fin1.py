from pg import *
O=pickle.load(open('br_X3_15.p','rb')); s,o=[x for x in O if x[1][1][4]==[0,0]][0]; print(s,o[1])
P,l,tr=pickle.load(open('r_X3.p','rb'))
L=[('',0,0)]*110+[('A',0,0)]*3+[('',0,0)]*5+[('A',0,0)]*3; L+=[('',0,0)]*(590-len(L))
L+=l[:790]+o[2]; print(len(L))
e=Biz('fin',secs=100); 
for b in L: e.step(*b)
for i in range(20): e.step('Z')
ph=e.rd(PH,20*0x3a0); e.c={}; print('replay identical:',any(ph[i*0x3a0:(i+1)*0x3a0]==o[0] for i in range(20)))
for i in range(60): e.step('')
e.save('/srv/bz/w/fin.State'); e.shot('/srv/bz/w/fin0.png'); pickle.dump((list(e.log),o[0]),open('fin.p','wb')); print(len(e.log)); e.close()
