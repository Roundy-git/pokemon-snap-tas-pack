from lib2 import *
e=Biz('t2'); e.load(S+'n_5_04.State')
for _ in range(4): e.step()
s=st(e); print(s); R=raw(e)
for k,m in R.items(): print(k,[round(q) for q in getpos(e,m)])
p2=getpos(e,R[2]); 
setpos(e,R[3],p2[0]+100,None,p2[2]+200)
AN={0x8015ebd0:'move',0x8015ee30:'idle',0x8015e8c0:'pulse',0x8015e6a0:'run',0x8015f3b0:'hit',0x8015f900:'react'}
def row(e,m): return [round(q,1) for q in getpos(e,m)],round(e.rf(m['rot']+12),2),AN.get(e.w(m['ud']+128),hex(e.w(m['ud']+128))),round(e.rf(m['o']+0x4c),1),round(e.rf(m['ud']+27*4))
for i in range(260):
    e.step('')
    if i<8 or i%8==0: print(i,[row(e,m) for m in raw(e).values()],flush=True)
    if i==150: e.save(S+'pair.State')
    if i==200: setpos(e,R[1],p2[0]-150,None,p2[2]-200); print('M1 moved')
e.close()
