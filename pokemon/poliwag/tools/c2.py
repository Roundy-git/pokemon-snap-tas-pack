from lib import *
e=open_('c2'); 
M=0x41C64E6D
for mode in ('','R'):
    e.load(W+'R1.State'); s=e.w(0x80040F40); o=[]
    for i in range(90):
        e.step(mode); n=0; s2=e.w(0x80040F40); q=s
        while q!=s2 and n<400: q=(q*214013+2531011)&0xffffffff; n+=1
        o.append(n); s=s2
    print(repr(mode),hex(s),o)
e.close()
