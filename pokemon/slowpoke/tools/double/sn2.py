import snipe as S,time
from s2bot import *
L=pickle.load(open('sn0.log','rb')); b=SB('sn2','sn0.State',L[0],secs=70); b.old=[]
o=b.e.step
def st2(bt='',x=0,y=0):
    print((x,y),end=' '); return o(bt,x,y)
b.e.step=st2
t=time.time(); r=S.snipe(b,(5492,-2446),nmax=110); print(r[:2],time.time()-t)
b.e.close()
