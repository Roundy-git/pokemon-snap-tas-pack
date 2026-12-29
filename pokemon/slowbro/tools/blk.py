import struct
R=open('/tmp/w/ram.bin','rb').read()
u=lambda a:struct.unpack('>I',R[a&0x7fffff:(a&0x7fffff)+4])[0]
s=lambda a:struct.unpack('>i',R[a&0x7fffff:(a&0x7fffff)+4])[0]
f=lambda a,n=1:struct.unpack('>%df'%n,R[a&0x7fffff:(a&0x7fffff)+4*n])
h=lambda a:struct.unpack('>h',R[a&0x7fffff:(a&0x7fffff)+2])[0]
def blocks():
    bs=u(0x8012AC90); L=u(bs); out=[]
    while u(L): out.append(u(L)); L+=4
    return out
def path(p):
    if not p: return None
    return R[p&0x7fffff],h(p+2),[f(u(p+8)+12*i,3) for i in range(h(p+2))],f(p+12)[0]
if __name__=='__main__':
    for i,d in enumerate(blocks()):
        print(i,hex(d),[round(x,2) for x in f(d+4,3)],round(f(d+16)[0],3),u(d+20))
        sp=u(d+0x1c)
        while sp and s(sp)!=-1 and s(sp)<2000 and s(sp):
            id=s(sp); w=f(sp+8,3)
            print('    id',id,'beh',s(sp+4),[round(a,1) for a in w],'scale',round(f(sp+0x20)[0],2),'path',(lambda p:p and (p[0],p[1],[tuple(round(c,2) for c in q) for q in p[2]][:9],p[3]))(path(u(sp+0x2c))) if id in(79,80) else '')
            sp+=0x30
    def tab(a):
        while True:
            c=s(a); st=u(a+4); v=f(a+8)[0]; x=u(a+12)
            print('   ',hex(c&0xffffffff),hex(st),round(v,1),hex(x)); a+=16
            if c==0x3a or c==58 or c==0 or c>200: break
    for n,a in(('slowbro main',0x802E2CA8),('towards',0x802E2D40),('eat',0x802E2D80),('eat2',0x802E2DC0),('slowpoke main',0x802E2AC4),('sp walk',0x802E2B3C),('sp eat',0x802E2B7C)): print(n); tab(a)
    print('rand',[(s(0x802E2D18+8*i),hex(u(0x802E2D1C+8*i))) for i in range(5)])
    print('init slowbro',f(0x802E2E04+0x10,7),'slowpoke',f(0x802E2BDC+0x10,7))
