from lib2 import *
tag=sys.argv[1]; e=start('ld2'+tag,'start'); L=pickle.load(open('b78.log','rb'))
if not os.path.exists('/srv/bz/w/i2300%s.State'%tag):
    for x in L[:2300]: e.step(*x)
    e.save('/srv/bz/w/i2300%s.State'%tag); 
for d in map(int,sys.argv[2:]):
    lo(e,'i2300'+tag); e.go('',d); n=0
    while e.w(e.w(0x80366BAC))<3: e.step('R'); n+=1
    Tl=e.w(0x80040CF4); 
    for i in range(12): e.step('R')
    o=[]
    for j in range(4): 
        T=e.w(0x80040CF4); o.append((T,e.w(0x80040CF8),[(round(z['at'])-2*T)%64 for z in pokes(e) if z['beh'] in(4,5)][:1])); e.step('R')
    print('d',d,'n',n,'Tload',Tl,o,flush=True)
e.close()
