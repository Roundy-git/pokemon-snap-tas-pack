import sys,struct,pickle,time; sys.path.insert(0,'/mnt/project-files/bizhawk')
from biz import Biz
F=lambda b:struct.unpack('>f',b)[0]; 
class G:
    def __init__(s,tag): s.e=Biz(tag)
    def mons(s):
        e=s.e; r=[]; o=e.w(0x8004A9F4)
        while o>>24==0x80:
            ud=e.w(o+0x58); d=e.w(o+0x48)
            if ud>>24==0x80 and d>>24==0x80:
                t=e.w(e.w(d+0x4c)) if 0 else e.w(d+0x4c)
                r.append((e.w(ud),o,ud,t))
            o=e.w(o+4)
        return r
    def org(s): b=s.e.w(0x80366BAC); return struct.unpack('>3f',s.e.rd(s.e.w(b+4)+4,12)),s.e.w(b)
    def pos(s,m):
        O,_=s.org(); x,y,z=struct.unpack('>3f',s.e.rd(m[3]+4+4,12)); yaw=s.e.rf(m[3]+4+0x10+4+4+4); return O[0]+x/100,O[1]+y/100,O[2]+z/100
    def wf(s,a,v): s.e.ev('memory.write_u32_be(%d,%d) return 1'%(a&0x7fffff,struct.unpack('>I',struct.pack('>f',v))[0])); s.e.c={}
