import pickle; from b import *
k=int(sys.argv[1]); I=pickle.load(open('/srv/bz/w/vul.p','rb')); P=open('/srv/v/rank.bin','rb').read()[k*0x3a0:(k+1)*0x3a0] if k>=0 else None
e=Biz('sp%d'%k,'/srv/bz/w/vul0.bk2',stop=False,secs=170); N=I['base']+20; f=0
while f<N: e.q('A'); f+=1
if P:
    open('/srv/bz/w/pp%d'%k,'wb').write(P); os.chmod('/srv/bz/w/pp%d'%k,0o644)
    print(e.ev('local f=io.open("/srv/bz/w/pp%d","rb"); local d=f:read("*a"); f:close(); for i=0,0x39C,4 do memory.write_u32_be(0xB0598+i,(string.unpack(">I4",d,i+1))) end return "ok"'%k))
    e.c={}; print('written',bytes(e.rd(0x800B0598,0x3a0))==P)
for a,s in I['mk']:
    if s in('oak1','album','p4'):
        while f<I['base']+a: e.q('A'); f+=1
        e.shot('/srv/bz/w/sp%d_%s.png'%(k,s))
        if s=='album': break
e.close()
