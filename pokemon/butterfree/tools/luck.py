import sys,time,pickle,struct,math; sys.path[:0]=['/srv/bz','/srv/bz/bfw','/mnt/project-files/bizhawk','/mnt/project-files/pokemon/scyther/tools']
from biz import Biz
from base import objs,cam,cart
class Run:
    """BizHawk plus the full input log since the menu, saved with every state"""
    def __init__(s,tag,secs): s.e=Biz(tag,secs=secs); s.e.step(); s.log=[]
    def start(s,state,log): s.e.load(state); s.log=[tuple(x) for x in log]
    def load(s,p): s.e.load(p); s.log=pickle.load(open(p+'.log','rb'))
    def save(s,p): s.e.save(p); pickle.dump(s.log,open(p+'.log','wb'))
    def step(s,b='',x=0,y=0): s.e.step(b,x,y); s.log.append((b,x,y))
    def blk(s): b=s.e.w(0x80366BAC); return s.e.w(b) if b>>24==0x80 else -1
    def steps(s): return s.e.w(0x80040CF4)
    def abc(s):
        """A,B,C -> dict(q, y, hover, counter); matched by path pointer"""
        r={}
        for o in objs(s.e):
            if o['id']!=12: continue
            ud=s.e.w(o['o']+0x58); k={0x8013438c:'A',0x801344c8:'B',0x8013464c:'C'}.get(s.e.w(ud+0xE8))
            if k: r[k]=dict(q=o['path'],y=o['p'][1],p=o['p'],hov=(s.e.w(ud+0x80)&0xffff)==0x6960,c=s.e.w(ud+0x90),t=o['t'])
        return r
