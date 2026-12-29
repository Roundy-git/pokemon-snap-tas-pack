"""render photos in colour through the report page: ren(list_of_bytes)->list of 284x212 PIL images"""
import sys,os,subprocess,pickle,uuid; sys.path.insert(0,'/tmp/w/emu')
def ren(ph,n=4):
    import time; from PIL import Image; ps=[]
    for i in range(n):
        c=ph[i::n]
        if c: f='/tmp/w/r'+uuid.uuid4().hex; pickle.dump(c,open(f,'wb')); ps.append((i,f,len(c),subprocess.Popen(['xvfb-run','-a','python3','/tmp/w/emu/ren.py',f],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL))); time.sleep(.3)
    out=[None]*len(ph)
    for i,f,k,p in ps:
        p.wait()
        for j in range(k): out[i+j*n]=Image.open(f'{f}_{j}.png').convert('RGB'); out[i+j*n].load(); os.remove(f'{f}_{j}.png')
        os.remove(f)
    return out
if __name__=='__main__':
    from emu import *
    f=sys.argv[1]; P=pickle.load(open(f,'rb')) if f!='mk' else None
    e=Emu('/mnt/project-files/Pokemon Snap (USA).z64'); A=0x80;D=0xB0000000; s=dict(i=0,k=0)
    ev=[(200,A),(330,A)]+[(400+14*i,D) for i in range(18)]
    def mk(e):
        e.btn.value=0
        if e.f==5: e.load('rep.st'); return
        for g,b in ev:
            if g<=e.f<g+4: e.btn.value=b
        if e.f==690: e.save('mrep.st')
        if e.f==740: e.stop()
    def cb(e):
        e.btn.value=0
        if e.f==5 or s['k']<0: e.load('mrep.st'); s['k']=0; return
        if e.f<6: return
        s['k']+=1; k=s['k']
        if k==4: e.wr(0x800C6480,P[s['i']])
        if 8<=k<12: e.btn.value=A
        if k==110:
            e.shot(f"{f}_{s['i']}.png"); s['i']+=1; s['k']=-1
            if s['i']==len(P): e.stop()
    e.run(mk if f=='mk' else cb)
