import os; os.environ['ROM']='/srv/bz/w/jp.z64'
import lib; from lib import *
MP={0x8034AB94:0x80335bb4,0x8034AB98:0x80335bb8,0x8034AE48:0x80335e68,0x8034AE4C:0x80335e6c,0x8034AF38:0x80335f58,0x8034AF2C:0x80335f4c,0x80382C30:0x8036d140,0x80382C1C:0x8036d12c,0x80382C20:0x8036d130,0x80382C24:0x8036d134,0x800AC0E0:0x800abbf0}
lib.AN.update({k-0x10b0:v for k,v in list(lib.AN.items())})
class J(B):
    def __init__(s,t): Biz.__init__(s,t,movie='',stop=False,secs=300)
    def rd(s,a,n):
        if a in MP: a=MP[a]
        elif 0x800B0598<=a<0x800B0598+60*0x3a0: a=a-0x800B0598+0x800afd58
        return Biz.rd(s,a,n)
    def step(s,b='',x=0,y=0): Biz.step(s,b,x,-y)
