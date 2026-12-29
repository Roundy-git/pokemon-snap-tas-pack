import os,subprocess,struct,sys,uuid
NM={0x80:'A',0x40:'B',0x20:'Z',0x10:'Start',0x400:'C_Down',0x200:'C_Left',0x100:'C_Right',0x800:'C_Up',0x1000:'R',0x2000:'L',8:'DPad_U',4:'DPad_D',2:'DPad_L',1:'DPad_R'}
YS=-1
class Bz:
    def __init__(s,t=100,movie='/srv/bz/w/orig.bk2',passive=False,nomovie=True,every=False,draw=False):
        g=uuid.uuid4().hex[:6]; W='/srv/bz/w/'; s.g=g
        for q in 'io': os.mkfifo(f'{W}f_{g}.{q}'); os.chmod(f'{W}f_{g}.{q}',0o666)
        open(f'{W}c_{g}.lua','w').write('return {i="%sf_%s.i",o="%sf_%s.o",nomovie=%s,passive=%s,every=%s,draw=%s}'%(W,g,W,g,*(str(v).lower() for v in(nomovie,passive,every,draw))))
        os.system(f'cp {W}bridge.lua {W}br_{g}.lua; chown ubuntu {W}*_{g}*')
        s.p=subprocess.Popen(['su','ubuntu','-c',f'BZT={W}c_{g}.lua /srv/bz/go.sh {W}br_{g}.lua {t} {movie}'])
        s.o=open(f'{W}f_{g}.o','rb'); s.i=open(f'{W}f_{g}.i','wb'); s.pg={}; s.log=[]
    def wait(s):
        l=s.o.readline(); s.pg={}
        if not l: raise EOFError
        _,a,b=l.split(); s.fc=int(a); s.step=int(b); return s.fc
    def cmd(s,c): s.i.write(c.encode()+b'\n'); s.i.flush()
    def go(s,v=0,x=None,y=None):
        if isinstance(v,int):
            sg=lambda q:q-256 if q>127 else q
            x=sg(v>>16&255) if x is None else x; y=max(-128,min(127,YS*sg(v>>24&255))) if y is None else y; v=' '.join(n for m,n in NM.items() if v&m)
        s.log.append((s.fc,v,x or 0,y or 0)); s.cmd(f'G {x or 0} {y or 0} {v}')
    def page(s,k):
        if k not in s.pg:
            s.cmd(f'R {k*1024} 1024'); h=s.o.readline().split()
            s.pg[k]=s.o.read(int(h[1])) if h[0]==b'B' else bytes.fromhex(h[1].decode())
        return s.pg[k]
    def rd(s,a,n):
        a&=0x7fffff; r=b''; k=a//1024
        while k*1024<a+n: r+=s.page(k); k+=1
        q=a%1024; return r[q:q+n]
    def w(s,a): return struct.unpack('>I',s.rd(a&~3,4))[0]
    def rf(s,a): return struct.unpack('>f',s.rd(a,4))[0]
    def save(s,n): s.cmd('S '+n)
    def load(s,n): s.cmd('L '+n); s.wait()
    def shot(s,n): s.cmd('P '+n)
    def close(s):
        s.cmd('X')
        try: s.p.wait(5)
        except Exception: pass
        os.system(f'rm -f /srv/bz/w/*_{s.g}*')
