import sys; sys.path.insert(0,'/root/w/t'); from lib import *
e=B('h',secs=150); e.step(); e.load(O+'g_800f20d0.st'); n0=e.cnt(); last=None; sh=0
for i in range(900):
    b='Z A' if i%4==0 and i>30 else 'Z'
    if i<60: e.track(b)
    else: e.step(b)
    m=e.mew() if e.w(0x8034AB94) else None
    k=(m['an'],m['hid'],m['gate'],e.w(0x80382C00)) if m else None
    if k!=last:
        print(i,k,'photos',e.cnt()-n0,flush=True); last=k
        if m and m['gate']: sh=i
    if sh and i-sh in(0,1,20,90,200) : e.shot(O+'h%d.png'%(i-sh))
    if i==80: e.shot(O+'h_80.png')
print('end photos',e.cnt()-n0)
for j in range(max(0,e.cnt()-2),e.cnt()): print(e.photo(j)[1])
e.close()
