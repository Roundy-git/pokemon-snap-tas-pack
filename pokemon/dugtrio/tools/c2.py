from emu import *; import pickle,time,sys
def pos(e,do):
    s=e.w(do+0x4c)
    if s:
        k=e.rd(s,3); c=s+4; P=None;Y=None
        for t in k:
            if t==1: P=[e.rf(c+4+4*i) for i in range(3)]; c+=0x10
            elif t==2: Y=e.rf(c+4+4); c+=0x14
            elif t==3: c+=0x10
        return P,Y
    return [e.rf(do+0x1c+4*i) for i in range(3)],e.rf(do+0x30)
def pokes(e):
    o=e.w(0x8004A9E8+12); r=[]
    while o and len(r)<40:
        ud=e.w(o+0x58); do=e.w(o+0x48)
        if ud>>24==0x80 and do>>24==0x80:
            P,Y=pos(e,do); r.append(dict(obj=o,id=e.w(ud),P=P,Y=Y,t=e.rf(o+0x4c),flags=e.w(o+0x50),ud=[e.w(ud+4*i) for i in range(68)]))
        o=e.w(o+4)
    return r
def snap(e):
    c=e.w(0x80382C30); mb=e.w(0x80366BA4)
    return dict(f=e.f,T=e.rf(0x800E6AEC),eye=[e.rf(c+0x3c+4*i) for i in range(3)],at=[e.rf(c+0x48+4*i) for i in range(3)],ms=[e.w(0x80366BA4+4*i) for i in range(16)],blk=e.w(mb) if mb>>24==0x80 else None,p=pokes(e))
if __name__=='__main__':
    e=Emu('/mnt/project-files/Pokemon Snap (USA).z64'); log=[]; t0=time.time()
    def cb(e):
        if e.f==5: e.load('beach.st')
        if e.f>8 and e.f%2==0: log.append(snap(e))
        if e.f%200==100: e.shot(f'/tmp/w/s{e.f:05d}.png')
        if e.f==1100: e.save('beach3.st')
        if e.f==1350: e.save('beach4.st')
        if e.f>=1600 or time.time()-t0>85: e.save('beach5.st'); pickle.dump(log,open('/tmp/w/log2.p','wb')); e.stop()
    e.run(cb); print(len(log),time.time()-t0)
