import sys; sys.path.insert(0,'/root/w/t'); from lib import *
e=B('k',secs=200); e.step(); e.load(O+'f.st'); n=e.cnt()
r,_=e.photo(0); r=bytearray(r); w=struct.unpack('>I',r[0x20:0x24])[0]; w=(w&~(63<<13))|(6<<13); r[0x20:0x24]=struct.pack('>I',w)
for j in range(0,0x3a0,4): e.ev('memory.write_u32_be(%d,%d)'%(0xB0598+0x3a0*n+j,struct.unpack('>I',r[j:j+4])[0]))
e.ev('memory.write_u32_be(%d,%d)'%(0xAC0E0,n+1)); e.c={}
print(n,e.cnt(),[e.photo(j)[1][0] for j in range(n+1)])
def wait(k):
    for _ in range(k): e.step()
e.step('Start'); wait(40); e.step('',0,-80); e.step('',0,-80); wait(20); e.shot(O+'k00.png'); e.step('A')
for s in range(1,30):
    wait(58); e.shot(O+'k%02d.png'%s); e.step('A') if s in(4,5,6,7,8) else e.step()
    if s==9: break
e.save(O+'k.st'); e.close()
