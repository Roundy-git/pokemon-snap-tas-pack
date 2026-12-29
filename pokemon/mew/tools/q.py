import sys; sys.path.insert(0,'/root/w/t'); from lib import *
e=B('q',secs=200); e.step()
def g(): p=e.w(e.w(0x8034AB98)+0x58); return hex(e.w(p+0xAC)),e.w(e.w(0x8034AB98)+0x50)&1
res={}
for z in range(1,12):
    e.load(O+'pf3.st'); e.step('A'); 
    for k in range(1,24): e.step('Z' if k>=z else '')
    r=g(); print('Z press at frame',z,'h2',e.mew()['h2'],'barrier graph',r,'UNBROKEN' if r[0]=='0x8034b478' else '',flush=True)
    if r[0]=='0x8034b478': res[z]=1; e.save(O+'glitch%d.st'%z)
if res:
    z=min(res); e.load(O+'glitch%d.st'%z); last=None
    for i in range(520):
        m=e.mew(); e.step('Z') if i<100 or m['hid'] else (e.track('Z A' if i%12==0 else 'Z'))
        k=(m['an'],m['hid'],g(),e.cnt())
        if k!=last: print(i,k,flush=True); last=k
        if i in(60,370,420,470): e.shot(O+'q%d.png'%i)
    print(e.photo(e.cnt()-1)[1]); e.save(O+'q.st')
    for i in range(30): e.step()
    e.shot(O+'q470.png')
e.close()
