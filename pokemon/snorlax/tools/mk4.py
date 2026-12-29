from c2 import *; import sys
e=Emu('/mnt/project-files/Pokemon Snap (USA).z64')
def cb(e):
    if e.f==5: e.load('c_1000.st')
    if e.f<10: return
    e.btn.value=0x400 if any(k<=e.f<k+3 for k in(20,80,140)) else 0
    if e.f==960: e.save('s4.st')
    if e.f%100==50:
        S=snap(e); print(e.f,[round(x) for x in S['eye']],[(round(q['t'],1),hex(q['ud'][32])) for q in S['p'] if q['id']==143],flush=True)
    if e.f>975: e.stop()
e.run(cb)
