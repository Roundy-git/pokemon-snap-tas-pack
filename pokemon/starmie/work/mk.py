import zipfile,pickle,sys
sys.path.insert(0,'/srv/star')
from B import lines
REF='/srv/bz/w/ref.bk2'
def build(topf='top5110.p',tail=None):
    L=lines(); score,f,o=pickle.load(open(topf,'rb')); rec,par,x,y,dn,v,I=o; src,a,m,gap,ln=par; seq=pickle.load(open('T%d.p'%(src-100),'rb'))[0]; on=set(range(a,a+m))|set(range(a+m+gap,a+ln+gap)); K2={'t42_0.p':86,'t41_2.p':86}[f]
    ride=[(('R' if n in on else '')+(' Z' if n>=100 else ''),-100 if 50<=n<78 else 0,100 if 50<=n<K2 else 0) for n in range(160)]
    iA=next(i for i,q in enumerate(I) if ' A' in q[0]); full=L[:8000]+[tuple(q) for q in seq]+ride+[tuple(q) for q in I[:iA+1]]; nA=len(full)-1
    return full+(tail if tail is not None else L[8693:]),nA,rec
def line(b,x,y):
    k=['DPad_U','DPad_D','DPad_L','DPad_R','Start','Z','B','A','C_Up','C_Down','C_Left','C_Right','L','R']; b=b.split(); return '|..|%5d,%5d,%s|'%(x,y,''.join(c if q in b else '.' for q,c in zip(k,'UDLRSZBAudlrlr')))
def write(dst,full,author='Icy, Roundy'):
    a=zipfile.ZipFile(REF); o=zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED)
    for n in a.namelist():
        d=a.read(n)
        if n=='Input Log.txt':
            t=d.decode('utf-8-sig'); nl='\r\n' if '\r\n' in t else '\n'; h=[l for l in t.splitlines() if not l.startswith('|')]; i=next(i for i,l in enumerate(h) if l.startswith('LogKey'))+1; d=nl.join(h[:i]+full+h[i:]+['']).encode()
        if n=='Header.txt': d=b''.join(b'Author '+author.encode()+l[len(l.rstrip(b'\r\n')):] if l.startswith(b'Author') else l for l in d.splitlines(True))
        o.writestr(n,d)
    o.close()
if __name__=='__main__':
    L=lines(); raw=[l for l in zipfile.ZipFile(REF).read('Input Log.txt').decode('utf-8-sig').splitlines() if l.startswith('|')]; bad=[(a,line(*b)) for a,b in zip(raw,L) if a!=line(*b)]; print('roundtrip bad',len(bad),bad[:2])
    full,nA,rec=build(); print(len(full),'A at',nA); write('/srv/bz/w/st5110.bk2',[raw[0]]+[line(*q) for q in full[1:]]); open('rec5110.bin','wb').write(rec)
