# play Icy's inputs with the simulator beside the game; save states, reads
import sys; sys.path.insert(0,'/srv/ga')
from ds import *
NMS=['DPad_U','DPad_D','DPad_L','DPad_R','Start','Z','B','A','C_Up','C_Down','C_Left','C_Right','L','R']
I=[l.rstrip('\r\n') for l in open('/tmp/arcbk/Input Log.txt',encoding='utf-8-sig') if l.startswith('|')]; L=[]
for l in I: _,_,v,_=l.split('|'); x,y,b=v.split(','); L.append((' '.join(NMS[i] for i,c in enumerate(b) if c!='.'),int(x),int(y)))
if __name__=='__main__':
    e=Biz('ma',movie='/srv/bz/w/icy.bk2',stop=False,secs=40)
    for i in range(760): e.q('A')
    e.save('/srv/ga/st/i760.State'); e.close()
    g=G('i',100); g.e.load(st('i760')); g.e.c={}; g.inp=[]; t0=time.time(); E_=[]; mx=0
    for i in range(760,4300):
        # joypad set applies to the frame about to run
        b,x,y=L[i]; g.step(b,x,y); E_.append(getattr(g,'last',0))
        if i in (2700,3100,3130,3200,3700,4040): g.save('ic%d'%i); print(i,round(getattr(g,'last',0),3),dsc(world(g)) if i>3080 else '',round(time.time()-t0),flush=True)
        if time.time()-t0>85: print('stop',i); break
    print('err',max(E_[200:]),sum(q>.02 for q in E_)); g.e.close()
