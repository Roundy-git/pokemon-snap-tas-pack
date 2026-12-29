import struct,difflib
us=open('/mnt/project-files/Pokemon Snap (USA).z64','rb').read(); jp=open('/root/w/jp.z64','rb').read()
def ins(r,a,b): return struct.unpack('>%dI'%((b-a)//4),r[a:b])
def msk(w):
    op=w>>26
    if op in(2,3): return (op,)
    if op==15: return (op,(w>>16)&31)           # lui
    if op in(9,35,43,49,57,33,37,41,32,36,40,53,61,13): 
        rs=(w>>21)&31
        return (op,rs,(w>>16)&31, (w&0xffff) if rs in(29,0) else 'x')
    return w
def locate(a,b):
    # find jp region by matching masked opcode stream anchors
    U=[msk(w) for w in ins(us,a,b)]; return U
import sys
J={}
def cmp(name,a,b,guess):
    U=[msk(w) for w in ins(us,a,b)]; ga=guess-0x800; V=[msk(w) for w in ins(jp,max(0,ga),guess+(b-a)+0x800)]
    s=difflib.SequenceMatcher(None,U,V,autojunk=False); ops=[o for o in s.get_opcodes() if o[0]!='equal']
    real=[o for o in ops if not(o[0]=='insert' and (o[1]==0 or o[1]==len(U)))]
    fr=[m for m in s.get_matching_blocks() if m.size>8]
    print(name,'insns',len(U),'diff chunks',len(real),'first match jp',hex(ga+4*fr[0].b-4*fr[0].a))
    uu=ins(us,a,b); vv=ins(jp,max(0,ga),guess+(b-a)+0x800)
    for o in real[:14]: print('  ',o[0],'US',hex(a+4*o[1]),[hex(x) for x in uu[o[1]:o[2]]][:6],'JP',hex(ga+4*o[3]),[hex(x) for x in vv[o[3]:o[4]]][:6])
def find(a,n=24):
    U=[msk(w) for w in ins(us,a,a+4*n)]; W=struct.unpack('>%dI'%(len(jp)//4),jp); f=U[0]; out=[]
    for i,w in enumerate(W):
        if msk(w)==f and all(msk(W[i+k])==U[k] for k in range(1,n)): out.append(i*4)
    return out
for n,a,b in (('photo 47380',0x47380,0x49400),('score',0x4B670,0x4CDB0),('rainbow',0x825E30,0x82A280),('player.c zoom/photo',0x4F0610,0x4F3700),('cutscene/pause',0x4F4100,0x4F7900),('pokemon.c states',0x4FEB90,0x503C10),('items',0x4F9B50,0x4FCFC0),('pokemon detect',0x4F8DE0,0x4F9B50)):
    for s in range(a,a+0x400,64):
        g=find(s)
        if g: break
    if not g: print(n,"no anchor"); continue
    cmp(n,a,b,g[0]-(s-a))
