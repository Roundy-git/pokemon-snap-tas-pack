from gb import *
# C-left timing: get cp after two C-lefts, then sign test of stick
e=Biz('a3',secs=100); t=time.time(); e.step(); e.load('/srv/bz/w/V80.State'); e.c={}; e.log=[]
def cur(e): g=[e.rf(0x80382C1C+4*i) for i in range(3)]; return g
for i in range(300):
    b='C_Left' if 20<=i<23 or 95<=i<98 else ''; x=y=0
    if 170<=i<180: x=40
    if 200<=i<210: y=40
    if i==240: e.save('/srv/bz/w/V2c.State'); 
    if 250<=i<253: b='B'
    e.step(b,x,y); c=cart(e); a=ang(e)
    if i%10==0 or i>=250 and i%2==0: print(i,T(e),round(c[1],4),round(c[2],3),round(a[0],3),round(a[1],3),[round(v) for v in a[2]],[round(v) for v in cur(e)],[round(e.rf(0x80382CA0+4*k),2) for k in range(3)],[tuple(round(v) for v in p) for p in items(e)],flush=True)
e.close()
