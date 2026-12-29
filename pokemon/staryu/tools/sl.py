from bot import *
M=0x80366BA4; e=Biz('sl',secs=80); e.step(); LG=[]
e.load('/srv/bz/w/R_b4.State'); e.step()
import random; random.seed(3); n=0; r=0; sx=0
while True:
    if n%7==0: r=random.random()<.45; sx=random.choice([0,0,30,-30,60])
    e.step('Z '*(n>150)+('R' if r else ''),sx if n<150 else 0,0); n+=1
    bl=e.w(M+8)
    if not bl or e.w(bl)==6: break
    uv=e.w(bl+0x14); cp=e.w(bl+0x18); nb=e.w(bl+12); row=dict(T=e.w(0x80040CF4),blk=e.w(bl),r=r,M=[e.w(M+4*i) for i in range(16)],at=e.w(uv+0x4c),sc=[e.w(e.w(cp+4*(j+1))+0x40) for j in(0,1)])
    try: ncp=e.w(nb+0x18); row['ns']=[e.w(e.w(ncp+4*(j+1))+0x40) for j in(0,1)]
    except Exception as x: row['ns']=None
    a=e.w(e.w(cp+4)+0x6c); k={}
    for j in (0,1):
        d=e.w(cp+4*(j+1)); a=e.w(d+0x6c); 
        while a>>24==0x80:
            q=e.rd(a+4,2)
            if q[0] in(4,8): k[j,q[0]]=(q[1],[e.w(a+8+4*i) for i in range(6)])
            a=e.w(a)
        k[j,'pos']=[e.w(d+0x1c+4*i) for i in range(3)]
    row['k']=k; LG.append(row)
pickle.dump(LG,open('sl.p','wb')); e.close()
f=lambda x:struct.unpack('>f',struct.pack('>I',x))[0]
for q in LG[::40]+LG[-3:]: print(q['T'],q['blk'],q['r'],[round(f(x),7) for x in q['M'][:2]+q['M'][9:11]],f(q['at']),[f(x) for x in q['sc']],q['ns'] and [f(x) for x in q['ns']])
print([hex(x) for x in LG[9]['M']])
