from lib2 import *
tag=sys.argv[1]; e=start('ld3'+tag,'start'); L=pickle.load(open('b78.log','rb'))
for x in L[:389]: e.step(*x)
e.save('/srv/bz/w/i389%s.State'%tag); L0=L[:389]
for d in map(int,sys.argv[2:]):
    lo(e,'i389'+tag); e.go('',d); f=0
    while 1:
        bi=e.w(e.w(0x80366BAC)); q=e.rf(0x80366BA4)
        if bi==3 and not f: f=e.w(0x80040CF4)
        if bi==3 and q>=.78: break
        e.step('R')
    e.save('/srv/bz/w/b78d%d.State'%d); pickle.dump(L0+e.log[1:] if 0 else L0+e.log,open('b78d%d.log'%d,'wb'))
    T=e.w(0x80040CF4); print('d',d,'Tload',f,'T',T,e.w(0x80040CF8),'n',len(e.log),hex(e.w(0x8033E138)),[(round(z['at'])-2*T)%64 for z in pokes(e) if z['beh'] in(4,5)],flush=True)
e.close()
