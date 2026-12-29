from sl import *
ph=open('/mnt/project-files/pokemon/snorlax/snorlax-4080-photo.bin','rb').read()
for k in range(12):
    v=struct.unpack('>I',ph[0x20+24*k:0x24+24*k])[0]
    if v>>19: print(k,v>>19,[round(x,1) for x in getpk(ph,k)])
E=struct.unpack('>3f',ph[8:20]);at=struct.unpack('>3f',ph[20:32])
def turn(p,dy,dp=0):
    E=struct.unpack('>3f',p[8:20]);a=struct.unpack('>3f',p[20:32]);d=[a[i]-E[i] for i in range(3)]
    y=math.atan2(d[0],d[2])+math.radians(dy);q=math.asin(d[1]/20)+math.radians(dp)
    return setf(p,20,E[0]+20*math.cos(q)*math.sin(y),E[1]+20*math.sin(q),E[2]+20*math.cos(q)*math.cos(y))
if __name__=='__main__':
    P=[turn(ph,d) for d in (0,-1,-2,-3,-4,-5,-6,-8,1,2,3)]+[turn(sv[0xcc80:0xcc80+0x3a0],0)]
    r=prun(P,dump=True); pickle.dump((P,r),open('/tmp/w/arm1.p','wb'))
    for d,(a,z) in zip((0,-1,-2,-3,-4,-5,-6,-8,1,2,3,'JOE'),r):
        print(d,a['score'],{k:a[k][:4] for k in('wide','px','clr','ctr','tot','pic')})
