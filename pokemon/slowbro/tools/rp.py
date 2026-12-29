from bz1 import *
import zipfile,os; ND=eval(os.environ.get("ND","()"))
def inputs(f):
    t=zipfile.ZipFile(f).read('Input Log.txt').decode('utf-8-sig').splitlines(); N=['DPad_U','DPad_D','DPad_L','DPad_R','Start','Z','B','A','C_Up','C_Down','C_Left','C_Right','L','R']; o=[]
    for l in t:
        if l[:1]=='|': x,y,b=l.split('|')[2].split(','); o.append((' '.join(n for n,c in zip(N,b) if c!='.'),int(x),int(y)))
    return o
IN=inputs('/srv/bz/w/r49.bk2')
IN=[(b.replace("C_Down","").strip() if i in ND else b,x,y) for i,(b,x,y) in enumerate(IN)]
class H(G):
    def __init__(s,tag): s.e=Biz(tag,movie='/srv/bz/w/r49.bk2'); 
    def bros(s):
        r=[]
        for m in s.mons():
            if m[0] in(79,80): 
                b=s.e.rd(m[2],0x120); w=struct.unpack('>72I',b); hd=[v&0xffff for v in w if 0x802E2C00<=v<0x802E2CA8]
                r.append((m,hd,struct.unpack('>I',s.e.rd(w[0x60//4]+0x1c,4))[0] if w[0x60//4]>>24==0x80 else 0))
        return r
    def photo(s,i=0): return s.e.rd(0x800B0598+0x3a0*i,0x3a0)
