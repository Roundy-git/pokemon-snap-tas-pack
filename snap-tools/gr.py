from bot import *
e=Emu('/mnt/project-files/Pokemon Snap (USA).z64'); d={}
def cb(e):
    if e.f==5: e.load('beach4.st')
    if e.f<14: return
    e.btn.value=0
    if e.f%5==0:
        for q in snap(e)['p']:
            g=q['ud'][43]
            if q['id']==52 and g>>24==0x80:
                k=(hex(q['obj'])[-5:],hex(q['ud'][32]),hex(g))
                if k in d: continue
                L=[]
                for i in range(16):
                    c=e.w(g+16*i)
                    if c in(0x3a,58) or c>60: L.append(('end',hex(c)));break
                    L.append((c,hex(e.w(g+16*i+4)),round(e.rf(g+16*i+8),1),hex(e.w(g+16*i+12))))
                d[k]=L; print(e.f,k,*L,sep='\n   ',flush=True)
    if e.f>700: e.stop()
e.run(cb)
