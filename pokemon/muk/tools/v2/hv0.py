from aim import *; from sh4 import info4
I,rec=pickle.load(open('FU.p','rb')); y0,p0=info4(rec)[1:3]
A=[(y0+a,p0+b) for a,b in ((0,0),(-.012,0),(.012,0),(0,.004),(0,-.004),(-.025,0.002),(.02,.003))]
def an(r,i,a,t): return setpk(r[:0x20+24*i]+struct.pack('>I',(89<<19)|(a<<13))+r[0x24+24*i:],i,t=t)
