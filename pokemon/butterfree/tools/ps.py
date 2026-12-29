from fin import *
w=int(sys.argv[1]); r=Thr('l%d'%w,100)
src='/srv/bz/w/L3_0.State'
for gap in eval(sys.argv[2]):
    r.load(src); o=[]
    def rec(tag):
        a=r.abc(); o.append((tag,r.steps()-S0,r.e.w(0x80040CF8)&0xff,round(a['A']['t']/.3) if 'A' in a else -1,round(cart(r.e)[0],4)))
    for i in range(4): r.step(); rec('')
    r.step('Start'); rec('S')
    for i in range(gap): r.step(); rec('p')
    r.step('Start'); rec('S2')
    for i in range(22): r.step(); rec('')
    print(w,'gap',gap,' '.join('%s%d/%d/%d'%x[:4] for x in o),flush=True)
r.e.close()
