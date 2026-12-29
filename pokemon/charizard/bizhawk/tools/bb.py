import sys,math,pickle,time; sys.path[:0]=['/srv/bz/py','/tmp/w/emu']
from biz import Biz
from lt import lsnap,view
import lt
class BB(Biz):
    f=0
    def stick(s,b='',x=0,y=0): s.step(b,int(x),int(y))
    def snap(s): return lsnap(s)
def menu(e):
    for _ in range(6): e.step()
    for _ in range(2):
        for _ in range(4): e.step('',0,-100)
        for _ in range(16): e.step()
    while e.n<110: e.step()
    e.step('A'); 
    while e.n<118: e.step()
    e.step('A')
