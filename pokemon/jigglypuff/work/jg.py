import sys; sys.path.insert(0,'/srv/dt')
import b; from g import *
import g as g_
class JG(G):
    def __init__(s,tag,secs=110,normal=False,movie='/srv/jp/icy.bk2'):
        if normal: os.environ['BZAPP']='/srv/bz/app'
        s.e=Biz('j'+tag,movie,secs=secs); s.inp=[]; s.z=None; s.up=(0,0,0); s.err=0; s.lag=[]
    def jm(s):
        """Jigglypuff and Koffing states"""
        e=s.e; o=e.w(0x8004A9F4); out=[]; k=0
        while o>>31 and k<80:
            k+=1; u=e.w(o+0x58)
            if u>>31 and e.w(u) in(39,109):
                t=e.w(e.w(o+0x48)+0x4c); x=struct.unpack('>3f',e.rd(t+8,12)); yaw=e.rf(t+0x20)
                out.append((e.w(u),o&0xffff,'%x'%(e.w(u+0x80)&0xfffff),e.rf(o+0x4c),x,yaw,e.w(u+0x14)))
            o=e.w(o+4)
        return out
NM_=['DPad_U','DPad_D','DPad_L','DPad_R','Start','Z','B','A','C_Up','C_Down','C_Left','C_Right','L','R']
def icy():
    o=[]
    for l in open('/srv/jp/bk/Input Log.txt',encoding='latin1'):
        if l.startswith('|') and l[1] in '.r' and l.count('|')>=3 :
            a=l.split('|')[2]; x,y,bb=a.split(','); o.append((' '.join(n for n,c in zip(NM_,bb.strip()) if c!='.'),int(x),int(y)))
    return o
