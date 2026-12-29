import r1; from f2 import *
tag,btn,zd=sys.argv[1:4]; e=start('q1'+tag,'V6_8_31_6'); e.go(); hold(e,3925); e.go('C_Up',2); e.go('',18); e.go('',40,0,70); print('T',T(e),[round(v,2) for v in ang(cam(e))]); 
def objs():
    o=e.w(0x8004A9F4); r=[]; n=0
    while o and n<80:
        n+=1; u=e.w(o+0x58); d=e.w(o+0x48); i=e.w(o); 
        p=None
        if d>>24==0x80:
            t=e.w(d+0x4c)
            if t>>24==0x80: p=[round(e.rf(t+8+4*k),1) for k in range(3)]
        r.append((hex(o),i,e.w(u) if u>>24==0x80 else None,p)); o=e.w(o+4)
    return r
a={x[0] for x in objs()}; e.go(btn,2); 
for k in range(24): 
    e.go('Z' if k>=int(zd) else '',2); 
    n=[x for x in objs() if x[0] not in a]; 
    if k%2==0: print(T(e),n[:4],flush=True)
    if k==6: e.shot('/srv/bz/w/q1%s.png'%tag)
print('cam',[round(v,1) for v in cam(e)[:3]]); e.close()
