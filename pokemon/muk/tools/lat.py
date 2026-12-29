from nav import *
import sys,math
btn=sys.argv[1]; p0=float(sys.argv[2]); tag=sys.argv[3]; more=sys.argv[4].split(',') if len(sys.argv)>4 else []
e=Biz('lat'+tag); e.step(); e.load('/srv/bz/w/n1100.State'); e.step()
st=0; k=0
while 1:
    p=e.w(e.w(0x80366BAC))+e.rf(0x80366BA4)
    if p>=p0 and st==0:
        for i in range(3): e.step(btn)
        st=1
    if more and p>=float(more[0].split(':')[0]):
        b=more.pop(0).split(':')[1]
        for i in range(3): e.step(b)
    e.step(); k+=1
    if k%40==0:
        c=e.w(0x80382C30); v=[e.rf(c+0x3c+4*i) for i in range(6)]
        print('%d p%.4f lat %.1f eye %.0f %.0f %.0f dir %.2f %.2f'%(e.w(0x80040CF4),p,e.rf(0x80366BA8),*v[:3],math.atan2(v[3]-v[0],v[5]-v[2]) if 1 else 0,0),flush=True)
    if p>1.6 or k>3400: break
e.close()
