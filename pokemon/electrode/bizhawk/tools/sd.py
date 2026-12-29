# seed test: sd.py tag seed(hex or none). seed is written in the menu, before the course loads
import sys; sys.path[:0]=['/tmp/w/bz','/tmp/w/emu']; from sm import *
T0=time.time(); tag,sd=sys.argv[1:3]; pre=pickle.load(open('pre.p','rb'))[0]; o=[x for x in pickle.load(open('k/win.p','rb')) if x['p']['pit']==-.0365][0]
r=Run(tag); e=r.e; S=0x80040F40; tr=[]; res=dict(seed=sd,seeds=[]); PH=0x800B0598
def m(): pp=e.w(M+8); return ((e.w(pp) if pp>>24==0x80 else -9)+e.rf(M)) if pp else -9
def look(): tr.append(((e.w(0x80040CF4)-F0)/2,round(m(),5)))
for i,(b,x,y) in enumerate(pre):
    if i==5 and sd!='none': e.ev('memory.write_u32_be(0x40F40,0x%s)'%sd)
    e.step(b,x,y)
    if i in (4,5,6,500,540,1889): res['seeds'].append((i,hex(e.w(S))))
    if i>520 and i%6==0: look()
print('t',time.time()-T0,flush=True); st='/srv/bz/w/seed_%s.State'%sd; e.save(st)
for i,(b,x,y) in enumerate(o["log"]):
    e.step(b,x,y)
    if i%6==0: look()
for _ in range(12): e.step()
res['ph']=[e.rd(PH,0x3a0)]; res['tr']=tr; pickle.dump(res,open('sd_%s.p'%sd,'wb'))
print('t',time.time()-T0,flush=True); g=r.go(o['p'],state=st); res['go']=g; pickle.dump(res,open('sd_%s.p'%sd,'wb')); e.close()
