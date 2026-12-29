"""score photos with the game's own code in BizHawk. Same results as snap-tools/oracle.py prun(), without building the rig.
prun([photo bytes, ...], n=copies in parallel) -> list of dicts (score, same, px, clr, ...). Command line: score.py photodata.bin ..."""
import os,struct,subprocess,sys,tempfile,time
D='/srv/bz/score'
def parse(r): return dict(wide=r[2:14],px=r[26:38],clr=r[38:50],ctr=r[50:62],tot=r[62:74],pic=r[74:86],score=r[86],same=r[87]>>16)
def prun(photos,n=4,secs=1800):
    n=max(1,min(n,len(photos)//40+1)); J=[]
    for k in range(n):
        d=tempfile.mkdtemp(dir='/srv/bz/w'); open(d+'/ph','wb').write(b''.join(photos[k::n]))
        subprocess.run('cp %s/scorefile.lua %s/s.lua; chown -R ubuntu %s'%(D,d,d),shell=True,check=True)
        J.append((d,subprocess.Popen(['su','ubuntu','-c','BZAPP=/srv/bz/fast SNAPDIR=%s PH=%s/ph OUT=%s/out /srv/bz/go.sh %s/s.lua %d /srv/bz/w/orig.bk2'%(D,d,d,d,secs)],stderr=subprocess.DEVNULL))); time.sleep(.5)
    res=[None]*len(photos)
    for k,(d,p) in enumerate(J):
        p.wait(); L=open(d+'/out').read().splitlines(); assert L and L[0][:3]!='ERR',L[:1]
        res[k::n]=[parse(list(map(int,l.split()))) for l in L]; subprocess.run(['rm','-r',d])
    return res
if __name__=='__main__':
    P=[open(f,'rb').read()[:0x3A0] for f in sys.argv[1:]]
    for f,r in zip(sys.argv[1:],prun(P)): print(os.path.basename(f),r['score'],'same-Pokemon bonus',r['same'],'pixels',[x for x in r['px'] if x])
