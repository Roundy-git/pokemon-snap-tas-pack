from look import *
import pickle,time
lg=pickle.load(open('k3a.log','rb')); print(type(lg),len(lg),lg[:1] if hasattr(lg,'__getitem__') else '')
e=Biz('u0',secs=100); t=time.time(); e.step(); e.load('/srv/bz/w/Gn.State'); sg=lambda:(e.rd(0x80040CF4,4),e.rd(0x80366BA4,8),e.rd(0x8004A9F0,16),struct.pack('>6f',*cam(e))); G=sg(); print(e.w(0x80040CF4)); e.load('/srv/bz/w/A0n.State'); e.c={}; n=0
while time.time()-t<80:
    e.step(); n+=1
    if n>1000 and n%1==0 and e.w(0x80040CF4)>=struct.unpack('>I',G[0])[0]:
        print(n,e.w(0x80040CF4),sg()==G)
        if e.w(0x80040CF4)>struct.unpack('>I',G[0])[0]: break
e.close()
