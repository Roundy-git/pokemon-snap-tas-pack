from g import *
e=Biz('p1'); menu(e)
seg=[('R',0,0)]*(2560-300)+P((40,),(3,'C_Right'),(170,),(3,'C_Left'),(20,))
for x in seg: e.step(*x)
def sg(): S=st(e); return S['T'],hex(e.w(0x80040F40)),round(S['p'],6),S['lat'],[round(q,3) for q in S['eye']]
print('A',e.n,sg()); a5L=sg()
for _ in range(218): e.step()
print('M',e.n,sg()); e.save('/srv/bz/w/fM.State'); pickle.dump(e.log,open('flog.p','wb'))
e.load('/srv/bz/w/v5L.State'); print('v5L',sg()); e.load('/srv/bz/w/v5M.State'); print('v5M',sg()); e.close()
