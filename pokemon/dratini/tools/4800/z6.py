from ctl import *; from dr import look,prun; 
K,PH,F,LG,R=pickle.load(open('z1_1.p','rb'))
e=Biz('p0'); e.load('/srv/bz/w/z1_1.State'); n=len(e.log); XX={14:9,15:10,16:9}; 
for i in range(28): e.step('Z',XX.get(i,0),11 if 12<=i<19 else 0)
for i in range(3): e.step('Z A')
for i in range(6): e.step('Z')
ph=e.rd(0x800B0598,0x3a0); tail=e.log[n:]; lg=LG[0][:len(LG[0])-(22+9)]
print(look(ph)[1:],len(lg)); pickle.dump((lg+tail,ph),open('z6.p','wb'))
sl=[ph[0x20+24*i:0x38+24*i] for i in range(12)]; i=[i for i in range(2) if math.dist(struct.unpack('>3f',sl[i][8:20]),(-5568.94,-199.5,40.86))>1][0]
if i: sl[0],sl[i]=sl[i],sl[0]
print(prun([ph[:0x20]+b''.join(sl)+ph[0x20+24*12:]],n=1)[0]); e.close()
