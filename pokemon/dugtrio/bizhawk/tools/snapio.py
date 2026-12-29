import sys,pickle,time,math,json; sys.path[:0]=['/srv/bz','/tmp/w/emu']
from biz import *
def dec(v):
    s=lambda q:q-256 if q&128 else q
    b=' '.join(n for n,k in (('R',0x1000),('Z',0x20),('A',0x80),('B',0x40),('C_Right',0x100),('C_Left',0x200),('C_Down',0x400),('C_Up',0x800)) if v&k)
    return b,s((v>>16)&255),-s((v>>24)&255)  # rig pitch sign is the opposite of BizHawk's
M=0x80366BA4; PH=0x800B0598
class Gm(Biz):
    f=0
    def mt(s): b=s.w(M+8); return s.w(b)+s.rf(M) if b>>24==0x80 else None
    def frame(s,v):
        """hold input v (rig format) until the game draws a new frame"""
        a=dec(v) if isinstance(v,int) else v; c=s.w(0x80040CF8); n=0
        while s.w(0x80040CF8)==c and n<200: s.step(*a); n+=1
        s.f+=1; return n

class Smooth:
    """human-like stick: capped tilt and capped change per drawn frame"""
    def __init__(s,cap=55,slew=9): s.x=s.y=0; s.cap=cap; s.sl=slew
    def __call__(s,v):
        sg=lambda q:q-256 if q&128 else q
        X,Y=[max(-s.cap,min(s.cap,sg((v>>k)&255))) for k in(16,24)]
        s.x+=max(-s.sl,min(s.sl,X-s.x)); s.y+=max(-s.sl,min(s.sl,Y-s.y))
        return (v&0xffff)|((s.x&255)<<16)|((s.y&255)<<24)
