from base import *
I=list(pickle.load(open('K0.root','rb')))[:173]; e=Biz('r0',secs=112); e.step(); lg=[]; t0=time.time(); inp=[]
def st(b): e.step(b); inp.append((b,0,0))
for b,x,y in I: e.step(b,x,y); inp.append((b,x,y))
while time.time()-t0<95:
    st('R')
    if len(inp)<200 or e.w(0x80382C30)>>24!=0x80 or not e.w(0x80366BAC): continue
    c=raw(e); lg.append((len(inp),c))
    if c['blk']==3 and c['p']>.02: break
print(len(inp),c); print(*meta(e),sep='\n'); e.save('/srv/st/B3.State'); pickle.dump((inp,lg),open('B3.p','wb')); e.close()
