import os,subprocess,struct,numpy as np,time,threading,signal
NM=['DPad_U','DPad_D','DPad_L','DPad_R','Start','Z','B','A','C_Up','C_Down','C_Left','C_Right','L','R']
class Biz:
    """drives BizHawk through srv.lua. memory reads are cached until the next frame"""
    def __init__(s,tag,movie='/srv/bz/w/orig.bk2',stop=True,secs=3000):
        d=s.d='/srv/bz/w/br_'+tag; os.makedirs(d,exist_ok=True)
        for n in('cmd','rsp'):
            p=d+'/'+n
            if os.path.exists(p): os.remove(p)
            os.mkfifo(p); os.chmod(p,0o666)
        os.system('cp /srv/bz/w/srv.lua %s/srv.lua; chown -R ubuntu %s'%(d,d))
        s.pr=subprocess.Popen(['su','ubuntu','-c','BRDIR=%s %s /srv/bz/go.sh %s/srv.lua %d %s'%(d,'BRSTOP=1' if stop else '',d,secs,movie)])
        s.o=open(d+'/cmd','w'); s.i=open(d+'/rsp','rb'); s.c={}; s.n=0; s.log=[]
    def q(s,l,n=1): s.o.write(l+'\n'); s.o.flush(); r=s.i.read(n); assert len(r)==n,'bizhawk gone'; return r
    def ev(s,l): s.o.write('E '+l+'\n'); s.o.flush(); return s.i.readline().decode().strip()
    def blk(s,b):
        if b not in s.c: s.c[b]=s.q('R %d 256'%(b*256),256)
        return s.c[b]
    def rd(s,a,n):
        a&=0x7fffff; b0=a>>8; b1=(a+n-1)>>8; r=b''.join(s.blk(b) for b in range(b0,b1+1)); o=a-(b0<<8); return r[o:o+n]
    def w(s,a): return struct.unpack('>I',s.rd(a,4))[0]
    def rf(s,a): return struct.unpack('>f',s.rd(a,4))[0]
    def step(s,b='',x=0,y=0): s.q('J %d %d %s'%(x,y,','.join(b.split()))); s.c={}; s.n+=1; s.log.append((b,x,y))
    def save(s,p): s.q('S '+p)
    def load(s,p): s.q('O '+p); s.c={}
    def shot(s,p): s.q('P '+p)
    def close(s):
        try: s.q('Q')
        except Exception: pass
        s.pr.wait()
