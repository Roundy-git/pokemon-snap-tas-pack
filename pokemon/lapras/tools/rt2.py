from ride import *
W='/srv/bz/w/'; O={}; J=eval(sys.argv[1]); tag=sys.argv[2]
r=Ride(tag,W+'p3.State'); e=r.e
def cnt(): return sum(e.w(0x800B0598+0x3a0*i) not in(0,0xfe000000) for i in range(20))
for s0,n,d in J:
    e.load(W+'p3.State'); e.c={}; r.X=None; r.idx(); AT=[]
    while r.ls()<6796:
        l=r.ls(); b='Z R' if s0<=l<s0+n else 'Z'
        if l>=6764+d and (e.n%4)<2: b+=' A'; AT.append(l)
        r.step(b)
    for _ in range(6): r.step('Z')
    c=cnt(); O[s0,n,d]=[e.rd(0x800B0598+0x3a0*i,0x3a0) for i in range(2,c)]
    f=lambda p:(round(struct.unpack('>f',p[8:12])[0],1),[round(struct.unpack('>f',p[0x24+24*i:0x28+24*i])[0],1) for i in range(12) if struct.unpack('>I',p[0x20+24*i:0x24+24*i])[0]>>19==131])
    print(s0,n,d,c,[f(p) for p in O[s0,n,d]],flush=True); pickle.dump(O,open('/srv/lp/rt2_%s.p'%tag,'wb'))
e.close()
