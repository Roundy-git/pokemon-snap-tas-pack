from rl import *; import mv,struct
I0=mv.inputs('/srv/pw/pw.bk2')
W='/srv/bz/w/'
def open_(tag,secs=3000):
    e=Biz(tag,movie='/srv/bz/w/pw.bk2',secs=secs); e.step(); return e
def mons(e): return {q['beh']:q for q in pokes(e,(60,))}
AN={0x801697d0:'run',0x8016dac0:'idA',0x8016d250:'idB',0x8016fdb0:'JMP',0x8016a500:'a0',0x8016b930:'a1',0x8016c340:'a2'}
def desc(e):
    c=cart(e); E,A=c['eye'],c['at']
    return 'T%d b%d p%.4f lat%.3f eye %s yaw %.3f pit %.3f | '%(c['T'],c['blk'],c['p'],c['lat'],[round(x) for x in E],math.atan2(A[0]-E[0],A[2]-E[2]),math.asin(max(-1,min(1,(A[1]-E[1])/20))))+' '.join('%d:%s@%.1f(%d,%d,%d)'%(b,AN.get(q['anim'],hex(q['anim'])),q['at'],q['x'],q['y'],q['z']) for b,q in sorted(mons(e).items()))+' it '+str([(i['id'],i['st'],[round(x) for x in i['p']]) for i in items(e)])+' seed %08x lock %x idx %x'%(e.w(0x80040F40),e.w(0x802E28AC)>>16,e.w(0x802E28B0)>>16)
T=lambda e:e.w(0x80040CF4)
