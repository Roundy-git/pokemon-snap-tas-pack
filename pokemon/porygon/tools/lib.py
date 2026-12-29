import sys; sys.path.insert(0,'/mnt/project-files/bizhawk')
from biz import *
import pickle,numpy as np
def fw(e,a,v): e.ev('memory.write_u32_be(0x%x,0x%08x)'%(a&0x7fffff,struct.unpack('>I',struct.pack('>f',v))[0])); e.c={}
def pos(e):
    b=e.w(0x80366BAC); idx=e.w(b); d=e.w(b+4); wp=[e.rf(d+4+4*i)*100 for i in range(3)]; c=e.w(0x80382C30)
    E=[e.rf(c+0x3c+4*i) for i in range(6)]; return idx,wp,[a+b for a,b in zip(E[:3],wp)],[a+b for a,b in zip(E[3:],wp)]
def prog(e): return e.w(e.w(0x80366BAC)),e.rf(0x80366BA4),e.rf(0x80366BA8)
def sheet(f,out,c=4,w=320,h=240):
    from PIL import Image
    W=Image.new('RGB',(c*w,h*((len(f)+c-1)//c)))
    for i,x in enumerate(f): W.paste(Image.open(x).convert('RGB').resize((w,h)),(i%c*w,i//c*h))
    W.save(out)
