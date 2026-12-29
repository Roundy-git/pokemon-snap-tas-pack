from rl import *
from b import st,Biz as B2
AN={0x80191b20:'idle',0x80190ac0:'walk',0x80191260:'run',0x801935b0:'hit',0x80193cd0:'fall',0x80191f40:'lie',0x80192340:'getup',0x801950b0:'eat'}
e=Biz('t3',secs=170); e.step(); e.load(st('start')); e.c={}; inp=[]; k=0; saved=0
while len(inp)<4200:
    c=cart(e)
    b='R' if c['blk']<3 else ''
    e.step(b); inp.append((b,0,0))
    if len(inp)%30==0:
        c=cart(e); P=pokes(e,(37,))
        if P or len(inp)%300==0: print(len(inp),c['T'],'q%.3f'%(c['blk']+c['p']),[round(x) for x in c['eye']],[(m['beh'],AN.get(m['anim'],hex(m['anim'])),round(m['x']),round(m['y']),round(m['z']),round(m['yaw'],2),round(m['pp'])) for m in P],flush=True)
    if c['blk']==1 and c['p']>.9 and not saved: saved=1; e.save(st('b1')); pickle.dump(inp,open('st/b1.p','wb'))
    if c['blk']>=4 and c['p']>.15: break
e.close()
