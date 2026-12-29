import sys,time,subprocess,pickle,os; sys.path.insert(0,'/tmp/w/emu')
import struct
sv=open('/tmp/w/roundy_save.fla','rb').read(); base=sv[0x42c0:0x42c0+0x3a0]
def parse(b):
    r=struct.unpack('>96i',b)
    return dict(wide=r[2:14],px=r[26:38],clr=r[38:50],ctr=r[50:62],tot=r[62:74],pic=r[74:86],score=r[86],same=r[87]>>16)
def run(photos,dump=False):
    """dump -> z buffers of LAST photo"""
    from emu import Emu
    e=Emu('/mnt/project-files/Pokemon Snap (USA).z64'); st={'p':0,'out':[],'z':[]}
    B=1 if dump else 1200
    def feed():
        b=photos[st['p']:st['p']+B]
        for i,p in enumerate(b): e.wr(0x80510000+i*0x3a0,p)
        e.ww(0x8050000c,1 if dump else 0); e.ww(0x80500008,0); e.ww(0x80500010,0); e.ww(0x80500004,len(b)); st['n']=len(b)
    def cb(e):
        if e.f==5: e.load('stub.st')
        if e.f==12: assert e.w(0x80500000)==0x1234; feed()
        if e.f>12 and e.w(0x80500008)==st['n']:
            for i in range(st['n']): st['out'].append(parse(e.rd(0x80680000+i*0x180,0x180)))
            if dump: st['z'].append(e.rd(0x80700000,0x27000))
            st['p']+=st['n']
            if st['p']>=len(photos): st['n']=-1; e.stop()
            else: feed()
    e.run(cb); return (st['out'],st['z']) if dump else st['out']
def prun(photos,dump=False,n=4):
    """parallel via subprocesses"""
    import uuid
    ch=[photos[i::n] for i in range(n)]; ps=[]
    for c in ch:
        if not c: continue
        f='/tmp/w/j'+uuid.uuid4().hex; pickle.dump((c,dump),open(f,'wb'))
        ps.append((f,subprocess.Popen(['xvfb-run','-a','python3','/tmp/w/emu/oracle.py',f],stdout=subprocess.DEVNULL,stderr=open(f+'.err','w'))))
        time.sleep(.3)
    res=[None]*len(photos)
    for k,(f,p) in enumerate(ps):
        p.wait(); r=pickle.load(open(f+'.out','rb')); r=list(zip(*r)) if dump else r
        res[k::n]=r
        for x in('','.out','.err'): os.remove(f+x)
    return res
def setf(p,o,*v): return p[:o]+struct.pack('>%df'%len(v),*v)+p[o+4*len(v):]
def setpk(p,i,x=None,y=None,z=None,yaw=None,t=None):
    for k,v in ((4,t),(8,x),(12,y),(16,z),(20,yaw)):
        if v is not None: p=setf(p,0x20+24*i+k,v)
    return p
def getpk(p,i): return struct.unpack('>5f',p[0x24+24*i:0x38+24*i])
if __name__=='__main__':
    c,d=pickle.load(open(sys.argv[1],'rb')); r=run(c,d); pickle.dump(r,open(sys.argv[1]+'.out','wb'))
