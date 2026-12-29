from p5 import *
c=C3('dit',{}); c.load(pickle.load(open('u2.p','rb'))); e=c.e
def st(a,n=4): return [(e.w(a+8*i) if 0 else e.w(a+8*i),hex(e.w(a+8*i+4))) for i in range(n)]
for a in(0x802C67E8,0x802C6964,0x802C6B28,0x802C7014,0x802C7120): print(hex(a),[(hex(e.w(a+4*i))) for i in range(10)])
for q in pokes(e,(1,)): u=q['u']; print(hex(q['o']),q['beh'],'at',q['at'],'proc',hex(e.w(u+0x94)),'words',[hex(e.w(u+4*i)) for i in range(0x24,0x32)], 'ctr',e.w(u+0xb4))
e.close()
